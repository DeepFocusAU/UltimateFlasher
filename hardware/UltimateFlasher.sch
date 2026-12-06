<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE eagle SYSTEM "eagle.dtd">
<eagle version="9.6.2">
<drawing>
<settings><setting alwaysvectorfont="no"/><setting verticaltext="up"/></settings>
<grid distance="0.1" unitdist="inch" unit="inch" style="lines" multiple="1" display="no" altdistance="0.01" altunitdist="inch" altunit="inch"/>
<layers>
<layer number="1" name="Top" color="4" fill="1" visible="yes" active="yes"/>
<layer number="16" name="Bottom" color="1" fill="1" visible="yes" active="yes"/>
<layer number="17" name="Pads" color="2" fill="1" visible="yes" active="yes"/>
<layer number="18" name="Vias" color="2" fill="1" visible="yes" active="yes"/>
<layer number="19" name="Unrouted" color="6" fill="1" visible="yes" active="yes"/>
<layer number="20" name="Dimension" color="15" fill="1" visible="yes" active="yes"/>
<layer number="21" name="tPlace" color="7" fill="1" visible="yes" active="yes"/>
<layer number="22" name="bPlace" color="7" fill="1" visible="yes" active="yes"/>
<layer number="23" name="tOrigins" color="15" fill="1" visible="yes" active="yes"/>
<layer number="24" name="bOrigins" color="15" fill="1" visible="yes" active="yes"/>
<layer number="25" name="tNames" color="7" fill="1" visible="yes" active="yes"/>
<layer number="26" name="bNames" color="7" fill="1" visible="yes" active="yes"/>
<layer number="27" name="tValues" color="7" fill="1" visible="yes" active="yes"/>
<layer number="28" name="bValues" color="7" fill="1" visible="yes" active="yes"/>
<layer number="29" name="tStop" color="7" fill="1" visible="yes" active="yes"/>
<layer number="30" name="bStop" color="7" fill="1" visible="yes" active="yes"/>
<layer number="31" name="tCream" color="7" fill="1" visible="yes" active="yes"/>
<layer number="32" name="bCream" color="7" fill="1" visible="yes" active="yes"/>
<layer number="35" name="tGlue" color="7" fill="1" visible="yes" active="yes"/>
<layer number="36" name="bGlue" color="7" fill="1" visible="yes" active="yes"/>
<layer number="39" name="tKeepout" color="4" fill="1" visible="yes" active="yes"/>
<layer number="40" name="bKeepout" color="1" fill="1" visible="yes" active="yes"/>
<layer number="41" name="tRestrict" color="4" fill="1" visible="yes" active="yes"/>
<layer number="42" name="bRestrict" color="1" fill="1" visible="yes" active="yes"/>
<layer number="43" name="vRestrict" color="2" fill="1" visible="yes" active="yes"/>
<layer number="44" name="Drills" color="7" fill="1" visible="yes" active="yes"/>
<layer number="45" name="Holes" color="7" fill="1" visible="yes" active="yes"/>
<layer number="46" name="Milling" color="3" fill="1" visible="yes" active="yes"/>
<layer number="47" name="Measures" color="7" fill="1" visible="yes" active="yes"/>
<layer number="48" name="Document" color="7" fill="1" visible="yes" active="yes"/>
<layer number="49" name="Reference" color="7" fill="1" visible="yes" active="yes"/>
<layer number="51" name="tDocu" color="7" fill="1" visible="yes" active="yes"/>
<layer number="52" name="bDocu" color="7" fill="1" visible="yes" active="yes"/>
<layer number="91" name="Nets" color="2" fill="1" visible="yes" active="yes"/>
<layer number="92" name="Busses" color="1" fill="1" visible="yes" active="yes"/>
<layer number="93" name="Pins" color="2" fill="1" visible="yes" active="yes"/>
<layer number="94" name="Symbols" color="4" fill="1" visible="yes" active="yes"/>
<layer number="95" name="Names" color="7" fill="1" visible="yes" active="yes"/>
<layer number="96" name="Values" color="7" fill="1" visible="yes" active="yes"/>
<layer number="97" name="Info" color="7" fill="1" visible="yes" active="yes"/>
<layer number="98" name="Guide" color="6" fill="1" visible="yes" active="yes"/>
</layers>
<schematic>
<libraries>
<library name="UltimateFlasher">
<packages>
<package name="PAD_S"><description>PAD_S</description>
<pad name="1" x="0" y="0" drill="0.7" diameter="1.4" shape="round"/>
</package>
<package name="PAD_L"><description>PAD_L</description>
<pad name="1" x="0" y="0" drill="0.9" diameter="1.7" shape="round"/>
</package>
<package name="SOIC8"><description>SOIC8</description>
<smd name="1" x="-2.7" y="1.905" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="2" x="-2.7" y="0.635" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="3" x="-2.7" y="-0.635" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="4" x="-2.7" y="-1.905" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="5" x="2.7" y="-1.905" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="6" x="2.7" y="-0.635" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="7" x="2.7" y="0.635" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<smd name="8" x="2.7" y="1.905" dx="1.55" dy="0.6" layer="1" roundness="0"/>
<wire x1="-1.950" y1="-2.450" x2="1.950" y2="-2.450" width="0.1" layer="51"/>
<wire x1="1.950" y1="-2.450" x2="1.950" y2="2.450" width="0.1" layer="51"/>
<wire x1="1.950" y1="2.450" x2="-1.950" y2="2.450" width="0.1" layer="51"/>
<wire x1="-1.950" y1="2.450" x2="-1.950" y2="-2.450" width="0.1" layer="51"/>
<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>
<circle x="-1.6" y="2.0" radius="0.12" width="0.24" layer="21"/>
</package>
<package name="R0402"><description>R0402</description>
<smd name="1" x="-0.5" y="0" dx="0.55" dy="0.6" layer="1" roundness="0"/>
<smd name="2" x="0.5" y="0" dx="0.55" dy="0.6" layer="1" roundness="0"/>
<wire x1="-0.500" y1="-0.250" x2="0.500" y2="-0.250" width="0.1" layer="51"/>
<wire x1="0.500" y1="-0.250" x2="0.500" y2="0.250" width="0.1" layer="51"/>
<wire x1="0.500" y1="0.250" x2="-0.500" y2="0.250" width="0.1" layer="51"/>
<wire x1="-0.500" y1="0.250" x2="-0.500" y2="-0.250" width="0.1" layer="51"/>
<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>
</package>
<package name="SOT23"><description>SOT23</description>
<smd name="1" x="-0.95" y="-1.15" dx="0.7" dy="1.0" layer="1" roundness="0"/>
<smd name="2" x="0.95" y="-1.15" dx="0.7" dy="1.0" layer="1" roundness="0"/>
<smd name="3" x="0" y="1.15" dx="0.9" dy="1.0" layer="1" roundness="0"/>
<wire x1="-1.450" y1="-0.650" x2="1.450" y2="-0.650" width="0.1" layer="51"/>
<wire x1="1.450" y1="-0.650" x2="1.450" y2="0.650" width="0.1" layer="51"/>
<wire x1="1.450" y1="0.650" x2="-1.450" y2="0.650" width="0.1" layer="51"/>
<wire x1="-1.450" y1="0.650" x2="-1.450" y2="-0.650" width="0.1" layer="51"/>
<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>
</package>
<package name="SOD323"><description>SOD323</description>
<smd name="C" x="-1.15" y="0" dx="0.7" dy="0.6" layer="1" roundness="0"/>
<smd name="A" x="1.15" y="0" dx="0.7" dy="0.6" layer="1" roundness="0"/>
<wire x1="-0.850" y1="-0.625" x2="0.850" y2="-0.625" width="0.1" layer="51"/>
<wire x1="0.850" y1="-0.625" x2="0.850" y2="0.625" width="0.1" layer="51"/>
<wire x1="0.850" y1="0.625" x2="-0.850" y2="0.625" width="0.1" layer="51"/>
<wire x1="-0.850" y1="0.625" x2="-0.850" y2="-0.625" width="0.1" layer="51"/>
<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>
<wire x1="-0.55" y1="-0.55" x2="-0.55" y2="0.55" width="0.15" layer="21"/>
</package>
<package name="C0603"><description>C0603</description>
<smd name="1" x="-0.8" y="0" dx="0.8" dy="0.95" layer="1" roundness="0"/>
<smd name="2" x="0.8" y="0" dx="0.8" dy="0.95" layer="1" roundness="0"/>
<wire x1="-0.800" y1="-0.400" x2="0.800" y2="-0.400" width="0.1" layer="51"/>
<wire x1="0.800" y1="-0.400" x2="0.800" y2="0.400" width="0.1" layer="51"/>
<wire x1="0.800" y1="0.400" x2="-0.800" y2="0.400" width="0.1" layer="51"/>
<wire x1="-0.800" y1="0.400" x2="-0.800" y2="-0.400" width="0.1" layer="51"/>
<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>
</package>
<package name="SOT23-5"><description>SOT23-5</description>
<smd name="1" x="-0.95" y="-1.2" dx="0.6" dy="1.0" layer="1" roundness="0"/>
<smd name="2" x="0" y="-1.2" dx="0.6" dy="1.0" layer="1" roundness="0"/>
<smd name="3" x="0.95" y="-1.2" dx="0.6" dy="1.0" layer="1" roundness="0"/>
<smd name="4" x="0.95" y="1.2" dx="0.6" dy="1.0" layer="1" roundness="0"/>
<smd name="5" x="-0.95" y="1.2" dx="0.6" dy="1.0" layer="1" roundness="0"/>
<wire x1="-1.450" y1="-0.800" x2="1.450" y2="-0.800" width="0.1" layer="51"/>
<wire x1="1.450" y1="-0.800" x2="1.450" y2="0.800" width="0.1" layer="51"/>
<wire x1="1.450" y1="0.800" x2="-1.450" y2="0.800" width="0.1" layer="51"/>
<wire x1="-1.450" y1="0.800" x2="-1.450" y2="-0.800" width="0.1" layer="51"/>
<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>
<circle x="-1.55" y="-1.2" radius="0.1" width="0.2" layer="21"/>
</package>
<package name="TP"><description>TP</description>
<smd name="1" x="0" y="0" dx="1.0" dy="1.0" layer="1" roundness="100"/>
</package>
</packages>
<symbols>
<symbol name="S_PAD_S">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="-5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-5.08" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
</symbol>
<symbol name="S_PAD_L">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="-5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-5.08" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
</symbol>
<symbol name="S_SOIC8">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-10.16" width="0.254" layer="94"/>
<wire x1="5.08" y1="-10.16" x2="-5.08" y2="-10.16" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-10.16" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-12.70" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
<pin name="2" x="-10.16" y="-2.54" length="middle"/>
<pin name="3" x="-10.16" y="-5.08" length="middle"/>
<pin name="4" x="-10.16" y="-7.62" length="middle"/>
<pin name="5" x="10.16" y="0.00" length="middle" rot="R180"/>
<pin name="6" x="10.16" y="-2.54" length="middle" rot="R180"/>
<pin name="7" x="10.16" y="-5.08" length="middle" rot="R180"/>
<pin name="8" x="10.16" y="-7.62" length="middle" rot="R180"/>
</symbol>
<symbol name="S_R0402">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="-5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-5.08" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
<pin name="2" x="10.16" y="0.00" length="middle" rot="R180"/>
</symbol>
<symbol name="S_SOT23">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-5.08" width="0.254" layer="94"/>
<wire x1="5.08" y1="-5.08" x2="-5.08" y2="-5.08" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-5.08" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-7.62" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
<pin name="2" x="-10.16" y="-2.54" length="middle"/>
<pin name="3" x="10.16" y="0.00" length="middle" rot="R180"/>
</symbol>
<symbol name="S_SOD323">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="-5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-5.08" size="1.778" layer="96">&gt;VALUE</text>
<pin name="C" x="-10.16" y="0.00" length="middle"/>
<pin name="A" x="10.16" y="0.00" length="middle" rot="R180"/>
</symbol>
<symbol name="S_C0603">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="-5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-5.08" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
<pin name="2" x="10.16" y="0.00" length="middle" rot="R180"/>
</symbol>
<symbol name="S_SOT23-5">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-7.62" width="0.254" layer="94"/>
<wire x1="5.08" y1="-7.62" x2="-5.08" y2="-7.62" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-7.62" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-10.16" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
<pin name="2" x="-10.16" y="-2.54" length="middle"/>
<pin name="3" x="-10.16" y="-5.08" length="middle"/>
<pin name="4" x="10.16" y="0.00" length="middle" rot="R180"/>
<pin name="5" x="10.16" y="-2.54" length="middle" rot="R180"/>
</symbol>
<symbol name="S_TP">
<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="2.54" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="-5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-5.08" y2="2.54" width="0.254" layer="94"/>
<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-5.08" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="0.00" length="middle"/>
</symbol>
</symbols>
<devicesets>
<deviceset name="D_PAD_S"><gates><gate name="G$1" symbol="S_PAD_S" x="0" y="0"/></gates><devices><device name="" package="PAD_S"><connects>
<connect gate="G$1" pin="1" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_PAD_L"><gates><gate name="G$1" symbol="S_PAD_L" x="0" y="0"/></gates><devices><device name="" package="PAD_L"><connects>
<connect gate="G$1" pin="1" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_SOIC8"><gates><gate name="G$1" symbol="S_SOIC8" x="0" y="0"/></gates><devices><device name="" package="SOIC8"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
<connect gate="G$1" pin="3" pad="3"/>
<connect gate="G$1" pin="4" pad="4"/>
<connect gate="G$1" pin="5" pad="5"/>
<connect gate="G$1" pin="6" pad="6"/>
<connect gate="G$1" pin="7" pad="7"/>
<connect gate="G$1" pin="8" pad="8"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_R0402"><gates><gate name="G$1" symbol="S_R0402" x="0" y="0"/></gates><devices><device name="" package="R0402"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_SOT23"><gates><gate name="G$1" symbol="S_SOT23" x="0" y="0"/></gates><devices><device name="" package="SOT23"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
<connect gate="G$1" pin="3" pad="3"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_SOD323"><gates><gate name="G$1" symbol="S_SOD323" x="0" y="0"/></gates><devices><device name="" package="SOD323"><connects>
<connect gate="G$1" pin="C" pad="C"/>
<connect gate="G$1" pin="A" pad="A"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_C0603"><gates><gate name="G$1" symbol="S_C0603" x="0" y="0"/></gates><devices><device name="" package="C0603"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_SOT23-5"><gates><gate name="G$1" symbol="S_SOT23-5" x="0" y="0"/></gates><devices><device name="" package="SOT23-5"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
<connect gate="G$1" pin="3" pad="3"/>
<connect gate="G$1" pin="4" pad="4"/>
<connect gate="G$1" pin="5" pad="5"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
<deviceset name="D_TP"><gates><gate name="G$1" symbol="S_TP" x="0" y="0"/></gates><devices><device name="" package="TP"><connects>
<connect gate="G$1" pin="1" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices></deviceset>
</devicesets>
</library>
</libraries>
<attributes/>
<variantdefs/>
<classes><class number="0" name="default" width="0" drill="0"/></classes>
<parts>
<part name="J1" library="UltimateFlasher" deviceset="D_PAD_S" device="" value="CHG+">
</part>
<part name="J2" library="UltimateFlasher" deviceset="D_PAD_S" device="" value="CHG-">
</part>
<part name="J3" library="UltimateFlasher" deviceset="D_PAD_L" device="" value="BAT+">
</part>
<part name="J4" library="UltimateFlasher" deviceset="D_PAD_L" device="" value="LEDB+">
</part>
<part name="J5" library="UltimateFlasher" deviceset="D_PAD_L" device="" value="LEDB-">
</part>
<part name="J6" library="UltimateFlasher" deviceset="D_PAD_S" device="" value="PZ+">
</part>
<part name="J7" library="UltimateFlasher" deviceset="D_PAD_S" device="" value="PZ-">
</part>
<part name="J8" library="UltimateFlasher" deviceset="D_PAD_L" device="" value="BAT-">
</part>
<part name="J9" library="UltimateFlasher" deviceset="D_PAD_L" device="" value="LEDA+">
</part>
<part name="J10" library="UltimateFlasher" deviceset="D_PAD_L" device="" value="LEDA-">
</part>
<part name="U2" library="UltimateFlasher" deviceset="D_SOIC8" device="" value="ATtiny412">
<attribute name="MPN" value="ATTINY412-SSNR" display="off"/>
<attribute name="LCSC" value="C1337190" display="off"/>
</part>
<part name="C3" library="UltimateFlasher" deviceset="D_R0402" device="" value="100nF">
<attribute name="MPN" value="CL05B104KO5NNNC" display="off"/>
<attribute name="LCSC" value="C1525" display="off"/>
</part>
<part name="Q1" library="UltimateFlasher" deviceset="D_SOT23" device="" value="AO3400A">
<attribute name="MPN" value="AO3400A" display="off"/>
<attribute name="LCSC" value="C20917" display="off"/>
</part>
<part name="R3" library="UltimateFlasher" deviceset="D_R0402" device="" value="100k">
<attribute name="MPN" value="0402WGF1003TCE" display="off"/>
<attribute name="LCSC" value="C25741" display="off"/>
</part>
<part name="Q2" library="UltimateFlasher" deviceset="D_SOT23" device="" value="AO3400A">
<attribute name="MPN" value="AO3400A" display="off"/>
<attribute name="LCSC" value="C20917" display="off"/>
</part>
<part name="R4" library="UltimateFlasher" deviceset="D_R0402" device="" value="100k">
<attribute name="MPN" value="0402WGF1003TCE" display="off"/>
<attribute name="LCSC" value="C25741" display="off"/>
</part>
<part name="R5" library="UltimateFlasher" deviceset="D_R0402" device="" value="1k">
<attribute name="MPN" value="0402WGF1001TCE" display="off"/>
<attribute name="LCSC" value="C11702" display="off"/>
</part>
<part name="C4" library="UltimateFlasher" deviceset="D_R0402" device="" value="10nF">
<attribute name="MPN" value="CL05B103KB5NNNC" display="off"/>
<attribute name="LCSC" value="C15195" display="off"/>
</part>
<part name="D1" library="UltimateFlasher" deviceset="D_SOD323" device="" value="1N5819WS">
<attribute name="MPN" value="1N5819WS" display="off"/>
<attribute name="LCSC" value="C191023" display="off"/>
</part>
<part name="R2" library="UltimateFlasher" deviceset="D_R0402" device="" value="100k">
<attribute name="MPN" value="0402WGF1003TCE" display="off"/>
<attribute name="LCSC" value="C25741" display="off"/>
</part>
<part name="C1" library="UltimateFlasher" deviceset="D_C0603" device="" value="4.7uF">
<attribute name="MPN" value="CL10A475KO8NNNC" display="off"/>
<attribute name="LCSC" value="C19666" display="off"/>
</part>
<part name="U1" library="UltimateFlasher" deviceset="D_SOT23-5" device="" value="MCP73831">
<attribute name="MPN" value="MCP73831T-2ACI/OT" display="off"/>
<attribute name="LCSC" value="C424093" display="off"/>
</part>
<part name="R1" library="UltimateFlasher" deviceset="D_R0402" device="" value="2k">
<attribute name="MPN" value="0402WGF2001TCE" display="off"/>
<attribute name="LCSC" value="C4109" display="off"/>
</part>
<part name="C2" library="UltimateFlasher" deviceset="D_C0603" device="" value="4.7uF">
<attribute name="MPN" value="CL10A475KO8NNNC" display="off"/>
<attribute name="LCSC" value="C19666" display="off"/>
</part>
<part name="TP1" library="UltimateFlasher" deviceset="D_TP" device="" value="UPDI">
</part>
</parts>
<sheets>
<sheet>
<plain/>
<instances>
<instance part="J1" gate="G$1" x="20.32" y="152.40"/>
<instance part="J2" gate="G$1" x="66.04" y="152.40"/>
<instance part="J3" gate="G$1" x="111.76" y="152.40"/>
<instance part="J4" gate="G$1" x="157.48" y="152.40"/>
<instance part="J5" gate="G$1" x="203.20" y="152.40"/>
<instance part="J6" gate="G$1" x="20.32" y="121.92"/>
<instance part="J7" gate="G$1" x="66.04" y="121.92"/>
<instance part="J8" gate="G$1" x="111.76" y="121.92"/>
<instance part="J9" gate="G$1" x="157.48" y="121.92"/>
<instance part="J10" gate="G$1" x="203.20" y="121.92"/>
<instance part="U2" gate="G$1" x="20.32" y="91.44"/>
<instance part="C3" gate="G$1" x="66.04" y="91.44"/>
<instance part="Q1" gate="G$1" x="111.76" y="91.44"/>
<instance part="R3" gate="G$1" x="157.48" y="91.44"/>
<instance part="Q2" gate="G$1" x="203.20" y="91.44"/>
<instance part="R4" gate="G$1" x="20.32" y="60.96"/>
<instance part="R5" gate="G$1" x="66.04" y="60.96"/>
<instance part="C4" gate="G$1" x="111.76" y="60.96"/>
<instance part="D1" gate="G$1" x="157.48" y="60.96"/>
<instance part="R2" gate="G$1" x="203.20" y="60.96"/>
<instance part="C1" gate="G$1" x="20.32" y="30.48"/>
<instance part="U1" gate="G$1" x="66.04" y="30.48"/>
<instance part="R1" gate="G$1" x="111.76" y="30.48"/>
<instance part="C2" gate="G$1" x="157.48" y="30.48"/>
<instance part="TP1" gate="G$1" x="203.20" y="30.48"/>
</instances>
<busses/>
<nets>
<net name="VIN_P" class="0">
<segment>
<pinref part="J1" gate="G$1" pin="1"/>
<wire x1="10.16" y1="152.40" x2="5.08" y2="152.40" width="0.1524" layer="91"/>
<label x="5.08" y="152.40" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="D1" gate="G$1" pin="A"/>
<wire x1="167.64" y1="60.96" x2="172.72" y2="60.96" width="0.1524" layer="91"/>
<label x="172.72" y="60.96" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="R2" gate="G$1" pin="1"/>
<wire x1="193.04" y1="60.96" x2="187.96" y2="60.96" width="0.1524" layer="91"/>
<label x="187.96" y="60.96" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="GND" class="0">
<segment>
<pinref part="J2" gate="G$1" pin="1"/>
<wire x1="55.88" y1="152.40" x2="50.80" y2="152.40" width="0.1524" layer="91"/>
<label x="50.80" y="152.40" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="J7" gate="G$1" pin="1"/>
<wire x1="55.88" y1="121.92" x2="50.80" y2="121.92" width="0.1524" layer="91"/>
<label x="50.80" y="121.92" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="J8" gate="G$1" pin="1"/>
<wire x1="101.60" y1="121.92" x2="96.52" y2="121.92" width="0.1524" layer="91"/>
<label x="96.52" y="121.92" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="U2" gate="G$1" pin="8"/>
<wire x1="30.48" y1="83.82" x2="35.56" y2="83.82" width="0.1524" layer="91"/>
<label x="35.56" y="83.82" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="C3" gate="G$1" pin="1"/>
<wire x1="55.88" y1="91.44" x2="50.80" y2="91.44" width="0.1524" layer="91"/>
<label x="50.80" y="91.44" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="Q1" gate="G$1" pin="2"/>
<wire x1="101.60" y1="88.90" x2="96.52" y2="88.90" width="0.1524" layer="91"/>
<label x="96.52" y="88.90" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="R3" gate="G$1" pin="2"/>
<wire x1="167.64" y1="91.44" x2="172.72" y2="91.44" width="0.1524" layer="91"/>
<label x="172.72" y="91.44" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="Q2" gate="G$1" pin="2"/>
<wire x1="193.04" y1="88.90" x2="187.96" y2="88.90" width="0.1524" layer="91"/>
<label x="187.96" y="88.90" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="R4" gate="G$1" pin="2"/>
<wire x1="30.48" y1="60.96" x2="35.56" y2="60.96" width="0.1524" layer="91"/>
<label x="35.56" y="60.96" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="C4" gate="G$1" pin="2"/>
<wire x1="121.92" y1="60.96" x2="127.00" y2="60.96" width="0.1524" layer="91"/>
<label x="127.00" y="60.96" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="R2" gate="G$1" pin="2"/>
<wire x1="213.36" y1="60.96" x2="218.44" y2="60.96" width="0.1524" layer="91"/>
<label x="218.44" y="60.96" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="C1" gate="G$1" pin="1"/>
<wire x1="10.16" y1="30.48" x2="5.08" y2="30.48" width="0.1524" layer="91"/>
<label x="5.08" y="30.48" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="2"/>
<wire x1="55.88" y1="27.94" x2="50.80" y2="27.94" width="0.1524" layer="91"/>
<label x="50.80" y="27.94" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="R1" gate="G$1" pin="1"/>
<wire x1="101.60" y1="30.48" x2="96.52" y2="30.48" width="0.1524" layer="91"/>
<label x="96.52" y="30.48" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="C2" gate="G$1" pin="2"/>
<wire x1="167.64" y1="30.48" x2="172.72" y2="30.48" width="0.1524" layer="91"/>
<label x="172.72" y="30.48" size="1.27" layer="95" xref="no"/>
</segment>
</net>
<net name="VBAT" class="0">
<segment>
<pinref part="J3" gate="G$1" pin="1"/>
<wire x1="101.60" y1="152.40" x2="96.52" y2="152.40" width="0.1524" layer="91"/>
<label x="96.52" y="152.40" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="J4" gate="G$1" pin="1"/>
<wire x1="147.32" y1="152.40" x2="142.24" y2="152.40" width="0.1524" layer="91"/>
<label x="142.24" y="152.40" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="J9" gate="G$1" pin="1"/>
<wire x1="147.32" y1="121.92" x2="142.24" y2="121.92" width="0.1524" layer="91"/>
<label x="142.24" y="121.92" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="U2" gate="G$1" pin="1"/>
<wire x1="10.16" y1="91.44" x2="5.08" y2="91.44" width="0.1524" layer="91"/>
<label x="5.08" y="91.44" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="C3" gate="G$1" pin="2"/>
<wire x1="76.20" y1="91.44" x2="81.28" y2="91.44" width="0.1524" layer="91"/>
<label x="81.28" y="91.44" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="3"/>
<wire x1="55.88" y1="25.40" x2="50.80" y2="25.40" width="0.1524" layer="91"/>
<label x="50.80" y="25.40" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="C2" gate="G$1" pin="1"/>
<wire x1="147.32" y1="30.48" x2="142.24" y2="30.48" width="0.1524" layer="91"/>
<label x="142.24" y="30.48" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="LB" class="0">
<segment>
<pinref part="J5" gate="G$1" pin="1"/>
<wire x1="193.04" y1="152.40" x2="187.96" y2="152.40" width="0.1524" layer="91"/>
<label x="187.96" y="152.40" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="Q2" gate="G$1" pin="3"/>
<wire x1="213.36" y1="91.44" x2="218.44" y2="91.44" width="0.1524" layer="91"/>
<label x="218.44" y="91.44" size="1.27" layer="95" xref="no"/>
</segment>
</net>
<net name="PZ_IN" class="0">
<segment>
<pinref part="J6" gate="G$1" pin="1"/>
<wire x1="10.16" y1="121.92" x2="5.08" y2="121.92" width="0.1524" layer="91"/>
<label x="5.08" y="121.92" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="R5" gate="G$1" pin="2"/>
<wire x1="76.20" y1="60.96" x2="81.28" y2="60.96" width="0.1524" layer="91"/>
<label x="81.28" y="60.96" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="C4" gate="G$1" pin="1"/>
<wire x1="101.60" y1="60.96" x2="96.52" y2="60.96" width="0.1524" layer="91"/>
<label x="96.52" y="60.96" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="LA" class="0">
<segment>
<pinref part="J10" gate="G$1" pin="1"/>
<wire x1="193.04" y1="121.92" x2="187.96" y2="121.92" width="0.1524" layer="91"/>
<label x="187.96" y="121.92" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="Q1" gate="G$1" pin="3"/>
<wire x1="121.92" y1="91.44" x2="127.00" y2="91.44" width="0.1524" layer="91"/>
<label x="127.00" y="91.44" size="1.27" layer="95" xref="no"/>
</segment>
</net>
<net name="GA" class="0">
<segment>
<pinref part="U2" gate="G$1" pin="3"/>
<wire x1="10.16" y1="86.36" x2="5.08" y2="86.36" width="0.1524" layer="91"/>
<label x="5.08" y="86.36" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="Q1" gate="G$1" pin="1"/>
<wire x1="101.60" y1="91.44" x2="96.52" y2="91.44" width="0.1524" layer="91"/>
<label x="96.52" y="91.44" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="R3" gate="G$1" pin="1"/>
<wire x1="147.32" y1="91.44" x2="142.24" y2="91.44" width="0.1524" layer="91"/>
<label x="142.24" y="91.44" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="GB" class="0">
<segment>
<pinref part="U2" gate="G$1" pin="4"/>
<wire x1="10.16" y1="83.82" x2="5.08" y2="83.82" width="0.1524" layer="91"/>
<label x="5.08" y="83.82" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="Q2" gate="G$1" pin="1"/>
<wire x1="193.04" y1="91.44" x2="187.96" y2="91.44" width="0.1524" layer="91"/>
<label x="187.96" y="91.44" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="R4" gate="G$1" pin="1"/>
<wire x1="10.16" y1="60.96" x2="5.08" y2="60.96" width="0.1524" layer="91"/>
<label x="5.08" y="60.96" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="PZ_MCU" class="0">
<segment>
<pinref part="U2" gate="G$1" pin="5"/>
<wire x1="30.48" y1="91.44" x2="35.56" y2="91.44" width="0.1524" layer="91"/>
<label x="35.56" y="91.44" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="R5" gate="G$1" pin="1"/>
<wire x1="55.88" y1="60.96" x2="50.80" y2="60.96" width="0.1524" layer="91"/>
<label x="50.80" y="60.96" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="UPDI" class="0">
<segment>
<pinref part="U2" gate="G$1" pin="6"/>
<wire x1="30.48" y1="88.90" x2="35.56" y2="88.90" width="0.1524" layer="91"/>
<label x="35.56" y="88.90" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="TP1" gate="G$1" pin="1"/>
<wire x1="193.04" y1="30.48" x2="187.96" y2="30.48" width="0.1524" layer="91"/>
<label x="187.96" y="30.48" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
</net>
<net name="VIN" class="0">
<segment>
<pinref part="D1" gate="G$1" pin="C"/>
<wire x1="147.32" y1="60.96" x2="142.24" y2="60.96" width="0.1524" layer="91"/>
<label x="142.24" y="60.96" size="1.27" layer="95" rot="R180" xref="no"/>
</segment>
<segment>
<pinref part="C1" gate="G$1" pin="2"/>
<wire x1="30.48" y1="30.48" x2="35.56" y2="30.48" width="0.1524" layer="91"/>
<label x="35.56" y="30.48" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="4"/>
<wire x1="76.20" y1="30.48" x2="81.28" y2="30.48" width="0.1524" layer="91"/>
<label x="81.28" y="30.48" size="1.27" layer="95" xref="no"/>
</segment>
</net>
<net name="PROG" class="0">
<segment>
<pinref part="U1" gate="G$1" pin="5"/>
<wire x1="76.20" y1="27.94" x2="81.28" y2="27.94" width="0.1524" layer="91"/>
<label x="81.28" y="27.94" size="1.27" layer="95" xref="no"/>
</segment>
<segment>
<pinref part="R1" gate="G$1" pin="2"/>
<wire x1="121.92" y1="30.48" x2="127.00" y2="30.48" width="0.1524" layer="91"/>
<label x="127.00" y="30.48" size="1.27" layer="95" xref="no"/>
</segment>
</net>
</nets>
</sheet>
</sheets>
</schematic>
</drawing>
</eagle>
