/*
 * UltimateFlasher - ATtiny412 twin Cree XM-L strobe
 * Ported from TinyFlasher v2 (firmware-t10/src/main.c).
 *
 *   PA7 (pin 3) - Q1 gate, LED A   (100k pull-down on board)
 *   PA1 (pin 4) - Q2 gate, LED B   (100k pull-down on board)
 *   PA2 (pin 5) - piezo switch input: PZ+ -> 1k -> PA2, 10 nF to GND at PZ+,
 *                 internal pull-up, switch pulses to GND (falling edge)
 *   PA0 (pin 6) - UPDI (programming only)
 *   PA6, PA3    - unused, input buffers disabled
 *
 * Behaviour
 *   - DOUBLE press toggles flashing on/off (single presses are ignored).
 *   - LED A: 16 ms flash every 125 ms, LED B: 16 ms flash every 312 ms.
 *   - Auto-off after 10 min. Any flash is hard-limited to 500 ms.
 *   - Low-battery cut-off (cell measured against the internal 1.1 V ref).
 *   - Between ticks the CPU sits in power-down; the RTC PIT (internal 32 kHz)
 *     wakes it every 15.6 ms. When idle the PIT is stopped too, so only the
 *     pin-change on PA2 can wake it (~0.1 uA MCU current).
 */
#include <Arduino.h>
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>

#define LED_A_bm   PIN7_bm
#define LED_B_bm   PIN1_bm
#define SW_bm      PIN2_bm
#define LED_MASK   (LED_A_bm | LED_B_bm)

/* All timing in RTC PIT ticks: 512 / 32768 Hz = 15.625 ms. */
#define FLASH_TICKS          1      /* 15.6 ms per flash                    */
#define PERIOD_A             8      /* LED A every 125 ms (8 Hz)            */
#define PERIOD_B             20     /* LED B every 312 ms (3.2 Hz)          */
#define MAX_ON_TICKS         32     /* 500 ms absolute flash limit          */
#define DEBOUNCE_TICKS       6      /* ~94 ms: edges inside = same press    */
#define DOUBLE_WINDOW_TICKS  40     /* second press within ~625 ms          */
#define LOCKOUT_TICKS        40     /* ignore switch ~625 ms after toggle   */
#define AUTO_OFF_TICKS       38400u /* 10 min                               */
#define VBAT_CHECK_TICKS     64     /* check the cell about once a second   */
#define VBAT_CUTOFF_MV       3100   /* stop / refuse to start below this    */

static_assert(FLASH_TICKS <= MAX_ON_TICKS, "flash longer than 500 ms limit");
static_assert(FLASH_TICKS < PERIOD_A && FLASH_TICKS < PERIOD_B, "LED would stay on");

static volatile uint8_t tick;
static volatile uint8_t press;

ISR(RTC_PIT_vect)
{
    RTC.PITINTFLAGS = RTC_PI_bm;
    tick = 1;
}

ISR(PORTA_PORT_vect)
{
    uint8_t f = PORTA.INTFLAGS;
    PORTA.INTFLAGS = f;
    if (f & SW_bm)
        press = 1;
}

static void pit_start(void)
{
    while (RTC.PITSTATUS & RTC_CTRLBUSY_bm) {}
    RTC.PITINTCTRL = RTC_PI_bm;
    RTC.PITCTRLA = RTC_PERIOD_CYC512_gc | RTC_PITEN_bm;
}

static void pit_stop(void)
{
    while (RTC.PITSTATUS & RTC_CTRLBUSY_bm) {}
    RTC.PITCTRLA = 0;
    RTC.PITINTFLAGS = RTC_PI_bm;
}

/* Cell voltage in mV: measure the 1.1 V internal reference with VDD as the
 * ADC reference. Only call with the LEDs off (no load sag). */
static uint16_t vbat_mv(void)
{
    VREF.CTRLA = VREF_ADC0REFSEL_1V1_gc;
    ADC0.CTRLC = ADC_SAMPCAP_bm | ADC_REFSEL_VDDREF_gc | ADC_PRESC_DIV4_gc;
    ADC0.MUXPOS = ADC_MUXPOS_INTREF_gc;
    ADC0.CTRLA = ADC_ENABLE_bm;
    for (uint8_t i = 0; i < 2; i++) {          /* first result after enabling is discarded */
        ADC0.COMMAND = ADC_STCONV_bm;
        while (!(ADC0.INTFLAGS & ADC_RESRDY_bm)) {}
    }
    uint16_t res = ADC0.RES;                   /* reading RES clears RESRDY */
    ADC0.CTRLA = 0;                            /* ADC off again for sleep */
    if (res == 0)
        return 0xFFFF;
    return (uint16_t)((1100UL * 1023UL) / res);
}

void setup(void)
{
    PORTA.OUTCLR = LED_MASK;
    PORTA.DIRSET = LED_MASK;
    PORTA.PIN2CTRL = PORT_PULLUPEN_bm | PORT_ISC_FALLING_gc;   /* PA2 is fully async: wakes from power-down */
    PORTA.PIN6CTRL = PORT_ISC_INPUT_DISABLE_gc;
    PORTA.PIN3CTRL = PORT_ISC_INPUT_DISABLE_gc;

    ADC0.CTRLA = 0;                             /* core init leaves the ADC enabled */

    while (RTC.STATUS) {}
    RTC.CLKSEL = RTC_CLKSEL_INT32K_gc;          /* ULP 32 kHz keeps running in power-down */

    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sei();
}

void loop(void)
{
    static uint8_t  running, pit_on;
    static uint8_t  debounce, window, lock;
    static uint8_t  count_a, count_b, vcheck;
    static uint16_t on_time;

    if (press) {
        press = 0;
        if (!pit_on) { pit_start(); pit_on = 1; }   /* need ticks for the timers below */

        if (!debounce && !lock) {
            debounce = DEBOUNCE_TICKS;
            if (window) {                        /* second press: toggle */
                window = 0;
                lock = LOCKOUT_TICKS;
                if (running) {
                    running = 0;
                } else if (vbat_mv() >= VBAT_CUTOFF_MV) {
                    running = 1;
                    count_a = count_b = vcheck = 0;
                    on_time = 0;
                }
            } else {
                window = DOUBLE_WINDOW_TICKS;    /* first press: wait for the second */
            }
        }
    }

    if (tick) {
        tick = 0;
        if (debounce) debounce--;
        if (window)   window--;
        if (lock)     lock--;

        if (running) {
            uint8_t out = 0;
            if (count_a < FLASH_TICKS) out |= LED_A_bm;
            if (count_b < FLASH_TICKS) out |= LED_B_bm;
            PORTA.OUT = (PORTA.OUT & ~LED_MASK) | out;

            if (++count_a >= PERIOD_A) count_a = 0;
            if (++count_b >= PERIOD_B) count_b = 0;
            if (++on_time >= AUTO_OFF_TICKS) running = 0;

            if (++vcheck >= VBAT_CHECK_TICKS && !out) {   /* measure between flashes */
                vcheck = 0;
                if (vbat_mv() < VBAT_CUTOFF_MV) running = 0;
            }
        }

        if (!running) {
            PORTA.OUTCLR = LED_MASK;
            if (!debounce && !window && !lock && pit_on) {   /* fully idle */
                pit_stop();
                pit_on = 0;
            }
        }
    }

    /* Sleep unless an event is pending. sei() takes effect after the next
     * instruction, so sleep_cpu() always runs before a pending interrupt. */
    cli();
    if (!tick && !press) {
        sleep_enable();
        sei();
        sleep_cpu();
        sleep_disable();
    }
    sei();
}
