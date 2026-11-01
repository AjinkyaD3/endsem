DATA = {
"3": {
 "aids": [
  "<b>One-line each: 1G analog voice, 2G digital voice + SMS, 3G mobile data and video, 4G all-IP broadband, 5G very fast + very low delay + huge number of devices.</b>",
  "<b>Technology names A-G-W-L-N</b> = <b>A</b>MPS (1G), <b>G</b>SM (2G), <b>W</b>-CDMA / UMTS (3G), <b>L</b>TE (4G), <b>N</b>R (5G).",
  "<b>5G triangle E-U-M</b> = <b>e</b>MBB (enhanced mobile broadband), <b>U</b>RLLC (ultra-reliable low-latency), <b>m</b>MTC (massive machine-type communication).",
  "<b>5G key technologies</b>: mmWave, massive MIMO, beamforming, small cells, network slicing, SDN / NFV, edge computing. Target figures: about 20 Gbit/s peak, 1 ms latency, 10<sup>6</sup> devices per km<sup>2</sup>.",
  "<b>Rates to remember</b>: 1G 2.4 kb/s, 2G 9.6 kb/s, 2.5G GPRS 171.2 kb/s, 3G 384 kb/s (up to 2 Mb/s), 4G 100 Mb/s to 1 Gb/s, 5G 1 to 20 Gb/s (peak, theoretical).",
  "<b>Switching</b>: 1G / 2G voice use circuit switching; 4G is fully packet (IP) switched; 2.5G added packet data (GPRS)."],
 "sketch": [
  "<b>Generations timeline (20 s)</b>: a horizontal arrow with five ticks 1G, 2G, 3G, 4G, 5G; under each write the technology (AMPS, GSM, UMTS, LTE, NR) and the main service.",
  "<b>5G triangle (15 s)</b>: draw a triangle with eMBB, URLLC, mMTC at the corners and a use case beside each (video, self-driving, sensors)."],
 "answers": [
  ("Explain 5G: technologies, advantages and disadvantages", "8-9 marks",
   """<p><b>Definition.</b> 5G is the fifth generation of mobile networks (standard: 3GPP New Radio, NR). It is designed for three kinds of use: <b>eMBB</b> (very high data rate), <b>URLLC</b> (ultra-reliable, very low latency) and <b>mMTC</b> (a huge number of IoT devices). Target figures: peak rate about 20 Gbit/s, latency about 1 ms, up to 10<sup>6</sup> devices per km<sup>2</sup>.</p>
<p><b>Key technologies (draw the architecture).</b> (1) <b>Millimetre-wave and sub-6 GHz bands</b> give wide bandwidth. (2) <b>Massive MIMO</b>: many antennas serve many users at once. (3) <b>Beamforming</b>: narrow beams follow the user. (4) <b>Small cells</b>: dense low-power base stations (the gNB) because mmWave has short range. (5) <b>Network slicing</b>: separate virtual networks for different services. (6) <b>SDN and NFV</b>: software-defined, virtualised core (5G Core with AMF, SMF, UPF). (7) <b>Edge computing (MEC)</b> puts servers near users to cut delay. (8) <b>Flexible numerology</b>: subcarrier spacing 15 &times; 2<sup>&mu;</sup> kHz.</p>
<p><b>Advantages.</b> Much higher speed, very low latency (remote surgery, autonomous cars), more connected devices (smart cities), better energy efficiency per bit, network slicing for business needs.</p>
<p><b>Disadvantages.</b> High cost of deployment (many small cells, new spectrum), short range and poor penetration of mmWave, battery drain, security and privacy of a larger attack surface, device compatibility, and rural coverage gaps.</p>"""),
  ("Explain the evolution of mobile generations from 1G to 5G and compare them", "9-10 marks",
   """<p><b>Evolution.</b> Each generation (about every ten years) changed the radio technology and the services.</p>
<table><tr><th>Generation</th><th>Period</th><th>Technology</th><th>Switching / access</th><th>Rate</th><th>Main service</th></tr>
<tr><td>1G</td><td>1980s</td><td>AMPS, NMT, TACS (analog)</td><td>Circuit, FDMA</td><td>about 2.4 kb/s</td><td>Voice only</td></tr>
<tr><td>2G / 2.5G</td><td>1990s</td><td>GSM, IS-95, GPRS, EDGE (digital)</td><td>Circuit (2.5G adds packet), TDMA / CDMA</td><td>9.6 kb/s; GPRS 171.2 kb/s</td><td>Voice, SMS, low-speed data</td></tr>
<tr><td>3G</td><td>2000s</td><td>UMTS / W-CDMA, CDMA2000, HSPA</td><td>Packet + circuit, CDMA</td><td>384 kb/s to 2 Mb/s (HSPA about 14 Mb/s)</td><td>Mobile internet, video calls</td></tr>
<tr><td>4G</td><td>2010s</td><td>LTE, LTE-Advanced (OFDMA, MIMO)</td><td>All-IP packet</td><td>100 Mb/s to 1 Gb/s</td><td>HD video, streaming, VoLTE</td></tr>
<tr><td>5G</td><td>2020s</td><td>NR (mmWave, massive MIMO)</td><td>All-IP, slicing</td><td>1 to 20 Gb/s</td><td>eMBB, URLLC, mMTC</td></tr></table>
<p><b>Trend.</b> From analog to digital, from voice to data, from circuit to packet switching, from FDMA to TDMA to CDMA to OFDMA, and from kilobits to gigabits per second. <b>Example:</b> a 100 MB file takes about 92 hours on 1G, 23 hours on 2G and about 8 seconds on 4G (peak rates).</p>""")]
},
"4": {
 "aids": [
  "<b>Mobile IP in three words: Discover, Register, Tunnel.</b> The mobile node discovers an agent (advertisement), registers its care-of address with the home agent, and the home agent tunnels packets to it.",
  "<b>Entities: MN, HN, HA, FA, CN, COA</b> (mobile node, home network, home agent, foreign agent, correspondent node, care-of address).",
  "<b>Triangular routing</b>: CN &rarr; HA &rarr; FA &rarr; MN, but MN &rarr; CN directly. Fix: route optimisation or reverse tunnelling (reverse tunnelling is used when ingress filtering or firewalls block the direct path).",
  "<b>Three encapsulations and their overhead</b>: IP-in-IP 20 bytes, minimal 8 (12) bytes, GRE 24 bytes.",
  "<b>COA types</b>: foreign-agent COA (FA's address, shared by many nodes) and co-located COA (an address the node gets itself, for example by DHCP).",
  "<b>Registration uses UDP port 434</b>; messages are Registration Request and Registration Reply."],
 "sketch": [
  "<b>Mobile IP (30 s)</b>: draw three clouds: Home network (HA), Internet, Foreign network (FA). Put MN in the foreign network and CN on the Internet. Draw a solid arrow CN &rarr; HA, a dashed arrow (tunnel) HA &rarr; FA &rarr; MN, and a thin arrow MN &rarr; CN.",
  "<b>Tunnel (15 s)</b>: draw a packet with two headers: outer (HA to COA) stuck on the original packet (CN to MN)."],
 "answers": [
  ("Explain Mobile IP: need, entities and data transfer with a diagram", "9 marks",
   """<p><b>Need.</b> A normal IP address identifies both a host and its network. If a laptop moves to another network it cannot keep its address (packets would go to the old network) and a new address would break existing connections. Mobile IP lets a node <b>keep one permanent (home) address</b> and still receive packets anywhere.</p>
<p><b>Entities.</b> <b>Mobile node (MN)</b> moves between networks. <b>Home agent (HA)</b> is a router in the home network that holds the MN's location. <b>Foreign agent (FA)</b> is a router in the visited network. <b>Care-of address (COA)</b> is the current temporary address (of the FA, or a co-located address). <b>Correspondent node (CN)</b> is the node communicating with the MN.</p>
<p><b>Working in three phases.</b> (1) <b>Agent discovery</b>: HA and FA broadcast <i>agent advertisements</i> (ICMP router discovery with a mobility extension); from the advertisement the MN knows whether it is at home or away and gets the COA. (2) <b>Registration</b>: the MN sends a Registration Request (through the FA) to the HA with its COA and lifetime; the HA records the binding and returns a Registration Reply. (3) <b>Data transfer</b>: the CN sends a packet to the MN's home address; the HA intercepts it and <b>tunnels</b> it (encapsulation) to the COA; the FA removes the outer header (decapsulation) and delivers it to the MN. The MN replies <b>directly</b> to the CN using its home address as the source.</p>
<p>Draw the three-network diagram with the tunnel, and mention triangular routing and its remedies (route optimisation, reverse tunnelling).</p>"""),
  ("Explain tunnelling, encapsulation and reverse tunnelling in Mobile IP", "9 marks",
   """<p><b>Tunnelling.</b> A tunnel is a <b>virtual path between the home agent and the care-of address</b>: the HA wraps each packet meant for the mobile node inside a new IP packet addressed to the COA, so the internet delivers it by normal routing. The tunnel exit (the FA, or the MN itself for a co-located COA) takes the original packet out.</p>
<p><b>Encapsulation</b> (adding the outer header at the HA) and <b>decapsulation</b> (removing it at the end of the tunnel). Three methods:</p>
<table><tr><th>Method</th><th>Extra bytes</th><th>Notes</th></tr>
<tr><td>IP-in-IP</td><td>20 (full outer header)</td><td>Mandatory; protocol field 4</td></tr>
<tr><td>Minimal encapsulation</td><td>8 (12 if the original source is included)</td><td>Less overhead; cannot be used with fragmented packets</td></tr>
<tr><td>GRE</td><td>24 (20 outer + 4 GRE)</td><td>Supports other protocols; more flexible</td></tr></table>
<p><b>Example (IP-in-IP).</b> Original: source CN, destination MN home address. After the HA: outer source = HA, outer destination = COA, protocol 4. For a 100-byte packet the overhead is 20/120 = 16.7%.</p>
<p><b>Reverse tunnelling.</b> Normally the MN sends packets directly to the CN with its home address as source. Routers that use <b>ingress filtering</b> drop such packets because the source address does not belong to the visited network, and firewalls may block them. In reverse tunnelling the MN (or FA) tunnels its packets <b>back to the HA</b>, which decapsulates and forwards them to the CN. It solves filtering and TTL problems and keeps the path symmetric, but it adds delay and load on the HA and makes triangular routing worse. Draw the figure with solid, dashed and reverse dashed arrows.</p>""")]
},
"5": {
 "aids": [
  "<b>I-TCP splits, Snooping spies, M-TCP freezes.</b> Indirect TCP <b>splits</b> the connection at the access point; Snooping TCP <b>spies</b> (buffers and retransmits locally, no split); Mobile TCP <b>freezes</b> the sender during disconnection.",
  "<b>Why plain TCP fails on wireless</b>: it treats every loss as congestion, so it shrinks the window even when the loss was a bit error or a handover.",
  "<b>I-TCP breaks end-to-end semantics</b> (the ACK to the sender may arrive before the data reaches the mobile); <b>Snooping TCP keeps it</b>.",
  "<b>Slow start doubles; congestion avoidance adds 1 per round; 3 duplicate ACKs &rarr; halve (fast retransmit and recovery); timeout &rarr; back to 1.</b>",
  "<b>M-TCP trick</b>: when the mobile is disconnected, set the sender's window to <b>zero</b> (the sender is persist-mode frozen); when it returns, reopen the window."],
 "sketch": [
  "<b>I-TCP (25 s)</b>: Fixed host &mdash; (TCP connection 1) &mdash; Access point / base station &mdash; (TCP connection 2, wireless) &mdash; Mobile host. Mark the middle box 'splits'.",
  "<b>Snooping TCP (20 s)</b>: same chain but one dashed connection end to end and a small box 'snooping agent: buffer and retransmit' on the access point.",
  "<b>cwnd graph (20 s)</b>: axes round trips and cwnd; exponential rise to ssthresh, linear rise after, drop to half on 3 duplicate ACKs, drop to 1 on timeout."],
 "answers": [
  ("Explain Indirect TCP and Snooping TCP", "9 marks",
   """<p><b>Problem.</b> Standard TCP assumes that packet loss means congestion. On a wireless link, loss is mostly caused by bit errors and handovers, so TCP wrongly reduces its window and throughput falls. Both schemes improve TCP over wireless links.</p>
<p><b>1. Indirect TCP (I-TCP).</b> The TCP connection is <b>split into two</b> at the access point (foreign agent): a normal TCP connection between the fixed host and the access point, and a second, wireless-optimised connection between the access point and the mobile host. The access point acts as a proxy: it acknowledges the fixed host's data and forwards it on the wireless side. <i>Advantages:</i> the wired TCP is not affected by wireless errors, the wireless side can use its own tuned protocol, losses are repaired locally and quickly. <i>Disadvantages:</i> <b>end-to-end semantics are lost</b> (the fixed host may get an ACK before the mobile receives the data), the access point must buffer data and can fail, and the state must move with the user at handover.</p>
<p><b>2. Snooping TCP.</b> The TCP connection stays <b>end to end</b>. A <b>snooping agent</b> at the access point watches (snoops) the packets and ACKs in both directions, <b>caches</b> unacknowledged data and, when it sees a lost packet (duplicate ACKs or a local timer), <b>retransmits locally</b> and suppresses the duplicate ACKs so that the sender does not reduce its window. <i>Advantages:</i> end-to-end semantics are kept, no change to the fixed host, the state is soft (loss of the agent only reduces performance). <i>Disadvantages:</i> does not help against long disconnections, may need extra support (selective NACKs) for the mobile, and snooping is not possible with encrypted headers.</p>
<p>Draw both diagrams and end with a 5-row comparison table (connection, semantics, buffering, handover, disconnection).</p>"""),
  ("Explain Mobile TCP (M-TCP): working, advantages and disadvantages", "8 marks",
   """<p><b>Aim.</b> M-TCP is designed for <b>frequent and long disconnections</b> (tunnels, dead spots) in which plain TCP would time out, reduce its window to one segment and restart with slow start.</p>
<p><b>Working (draw).</b> Like I-TCP, the connection is <b>split</b> at a <b>supervisory host (SH)</b>, normally near the foreign agent. (1) Between the fixed host and the SH, an <b>unmodified TCP</b> is used (called the <i>SH-TCP</i>). (2) Between the SH and the mobile host, an <b>optimised TCP</b> (called <i>M-TCP</i>) is used. (3) The SH does <b>not acknowledge the last byte</b> it receives until the mobile host has acknowledged it. (4) When the SH detects that the mobile is <b>disconnected</b> (no ACKs), it sets the sender's <b>window to zero</b> by sending an ACK for the last byte with window size 0; the sender enters persist mode and <b>freezes</b> (no timeout, no slow start, window kept). (5) When the mobile reconnects, the SH reopens the window and the sender continues at <b>full speed</b>.</p>
<p><b>Advantages.</b> Preserves end-to-end semantics for acknowledged data (the last byte is not ACKed early); no timeout or slow start after disconnection; the SH needs no retransmission buffer; works well for long outages.</p>
<p><b>Disadvantages.</b> Loss on the wireless link is not repaired locally, so the wireless TCP needs its own handling; the SH is extra equipment and state; the changes needed on the mobile side; the SH must move at handover.</p>
<p><b>Example.</b> A 20-second disconnection costs standard TCP about 13 seconds of lost time (idle until the 31st second plus slow start); M-TCP saves about 11 + 2 = 13 seconds.</p>""")]
},
"6": {
 "aids": [
  "<b>Android stack bottom to top: Kernel, Libraries + Runtime, Framework, Apps</b> (Linux kernel &rarr; native libraries and ART &rarr; application framework &rarr; applications).",
  "<b>Android components A-S-B-C</b> = <b>A</b>ctivity (a screen), <b>S</b>ervice (background work), <b>B</b>roadcast receiver (system messages), <b>C</b>ontent provider (shared data).",
  "<b>iOS layers bottom to top: Core OS, Core Services, Media, Cocoa Touch.</b>",
  "<b>Mobile OS constraints</b>: limited battery, CPU, memory, small screen, touch input, intermittent network, security and privacy.",
  "<b>App store split</b> usually 70 : 30 (developer : store); developers use Xcode + Swift for iOS and Android Studio + Kotlin / Java for Android.",
  "<b>Windows Phone and BlackBerry are discontinued</b> (Windows 10 Mobile support ended 10 Dec 2019; BlackBerry 10 end of life 4 Jan 2022): write 'legacy' next to them."],
 "sketch": [
  "<b>Android architecture (30 s)</b>: four stacked bars; bottom 'Linux kernel (drivers, power)', then 'Libraries (SQLite, OpenGL) + Android Runtime', then 'Application framework (Activity, Content, Notification managers)', top 'Applications'.",
  "<b>Mobile OS (20 s)</b>: a stack of Hardware &rarr; Kernel &rarr; Middleware &rarr; Application framework &rarr; Apps."],
 "answers": [
  ("What is a mobile operating system? Explain its components, constraints and special requirements", "9-10 marks",
   """<p><b>Definition.</b> A mobile operating system manages the hardware and software of a smartphone or tablet and provides the platform on which apps run. Examples: Android, iOS, HarmonyOS; legacy: Symbian, BlackBerry OS, Windows Phone.</p>
<p><b>Components (draw the stack).</b> (1) <b>Kernel</b>: process, memory and power management, drivers. (2) <b>Middleware / libraries</b>: graphics, database, media, telephony, connectivity (Bluetooth, Wi-Fi, GPS). (3) <b>Application framework</b>: APIs for apps (activity, notifications, location). (4) <b>User interface</b>: touch UI, gestures, home screen. (5) <b>Applications</b> and the <b>app store</b>.</p>
<p><b>Constraints.</b> Limited <b>battery</b>, <b>CPU and memory</b>, small <b>screen</b>, no keyboard or mouse (touch), unreliable and slow <b>network</b>, limited <b>storage</b>, and the need for strong <b>security and privacy</b>.</p>
<p><b>Special requirements.</b> <b>Power management</b> (sleep modes, background limits), <b>efficient memory use</b> (closing the least-recently-used app), <b>responsive touch UI</b> (a frame in about 16 ms at 60 Hz), <b>multitasking with limits</b>, <b>sandboxing and permissions</b>, connectivity with handover between networks, easy updates, and support for many screen sizes and sensors.</p>
<p><b>Examples and comparison.</b> Android is open-source (Linux kernel, Java / Kotlin); iOS is closed (Apple hardware, Swift) with a strict app store. Add a short comparison table (vendor, kernel, language, store, openness).</p>"""),
  ("Explain the iOS SDK and the Android SDK", "8-9 marks",
   """<p><b>SDK.</b> A Software Development Kit is a set of tools, libraries, APIs, documentation, samples and an emulator that developers use to build apps for a platform.</p>
<p><b>Android SDK.</b> <b>Tools:</b> Android Studio (IDE), Gradle build, emulator, ADB, debugger. <b>Languages:</b> Kotlin and Java. <b>Architecture:</b> Linux kernel &rarr; libraries and Android Runtime (ART) &rarr; application framework &rarr; apps. <b>Components:</b> Activity (a screen), Service (background task), Broadcast receiver (system events), Content provider (shared data); described in the manifest file. <b>UI:</b> XML layouts, density-independent pixels (dp). <b>Distribution:</b> Google Play, installed as APK / AAB.</p>
<p><b>iOS SDK.</b> <b>Tools:</b> Xcode (only on macOS), Interface Builder, iOS Simulator, Instruments. <b>Languages:</b> Swift and Objective-C. <b>Layers:</b> Core OS, Core Services, Media, Cocoa Touch (UIKit for the user interface). <b>Design pattern:</b> MVC. <b>Distribution:</b> Apple App Store after review; apps are signed with Apple certificates.</p>
<table><tr><th>Point</th><th>Android</th><th>iOS</th></tr>
<tr><td>IDE</td><td>Android Studio (any OS)</td><td>Xcode (macOS only)</td></tr>
<tr><td>Language</td><td>Kotlin, Java</td><td>Swift, Objective-C</td></tr>
<tr><td>Store</td><td>Google Play (and others)</td><td>App Store only</td></tr>
<tr><td>Devices</td><td>Many makers, many screen sizes</td><td>Apple devices only</td></tr>
<tr><td>Kernel</td><td>Linux</td><td>XNU (Darwin)</td></tr></table>
<p>Legacy SDKs (BlackBerry, Windows Phone) are discontinued but are named in the syllabus.</p>""")]
}
}
