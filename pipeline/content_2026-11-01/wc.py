DATA = {
"3": {
 "aids": [
  "<b>Multiple access F-T-C-S</b> = <b>F</b>requency (FDMA), <b>T</b>ime (TDMA), <b>C</b>ode (CDMA), <b>S</b>pace (SDMA); IDMA = <b>I</b>nterleaver, OFDMA = <b>O</b>rthogonal subcarriers per user.",
  "<b>GSM TDMA numbers</b>: 200 kHz carrier, 8 slots, frame 4.615 ms, slot 0.577 ms, 156.25 bit periods per slot, 270.8 kb/s.",
  "<b>OFDM in one line</b>: subcarrier spacing &Delta;f = 1/T, so each subcarrier's peak falls on the zeros of the others (orthogonal). <b>Transmitter: IFFT + cyclic prefix; receiver: remove prefix + FFT.</b>",
  "<b>Cyclic prefix guards against inter-symbol interference</b>; drawback of OFDM is a high peak-to-average power ratio (PAPR).",
  "<b>MIMO: multiplexing = more speed, diversity = more reliability.</b> Capacity grows about linearly with min(N<sub>t</sub>, N<sub>r</sub>).",
  "<b>CDMA: spread, add, de-spread</b>; users share the same band and time; codes are orthogonal (Walsh)."],
 "sketch": [
  "<b>TDMA frame (15 s)</b>: a long box divided into 8 slots with 'User 1 ... User 8'; write 'frame = 4.615 ms' and 'guard time' between slots.",
  "<b>OFDM spectrum (20 s)</b>: five overlapping sinc-shaped humps, each peak sitting where the others cross zero.",
  "<b>OFDM transmitter (30 s)</b>: Data &rarr; Encoder &rarr; QAM mapper &rarr; Serial-to-parallel &rarr; IFFT &rarr; Add cyclic prefix &rarr; D/A &rarr; RF; the receiver is the same chain reversed."],
 "answers": [
  ("What is TDMA? Explain how TDMA is useful in wireless communication with a suitable example", "9 marks",
   """<p><b>Definition.</b> Time Division Multiple Access is a multiple-access technique in which <b>one frequency channel is shared by several users, each given a different time slot</b> in a repeating frame. A user transmits a short burst only in its own slot; the digital data is compressed in time.</p>
<p><b>Working (draw the frame).</b> (1) The carrier is divided into <b>frames</b>, each with N <b>slots</b>. (2) The base station assigns one slot per frame to each user. (3) The user sends a <b>burst</b> containing preamble, tail bits, training (synchronisation) bits, data and a <b>guard time</b>. (4) Guard times prevent overlap caused by different propagation delays; strict <b>synchronisation</b> is required. (5) Uplink and downlink use different carriers (FDD) or different slots (TDD).</p>
<p><b>Features / usefulness.</b> Digital, burst transmission; many users on one carrier (higher capacity than FDMA); <b>battery saving</b> because the transmitter is off outside its slot; <b>easier handoff</b> because the mobile can monitor neighbouring cells in its idle slots; flexible data rate by giving more slots; no inter-user interference in time.</p>
<p><b>Example: GSM.</b> A 200 kHz carrier is divided into frames of 4.615 ms with 8 slots, so a slot lasts 0.577 ms and holds 156.25 bit periods; the channel rate is 8 &times; 156.25 / 4.615 ms = 270.8 kb/s and 8 users share one carrier.</p>
<p><b>Disadvantages:</b> synchronisation overhead, guard-time loss, multipath problems at high rates. Compare briefly with FDMA and CDMA.</p>"""),
  ("What is OFDM? Also explain the OFDMA transmitter and receiver", "9 marks",
   """<p><b>Definition.</b> Orthogonal Frequency Division Multiplexing splits a high-rate data stream into <b>many low-rate streams sent in parallel on closely spaced orthogonal subcarriers</b>. The subcarrier spacing is &Delta;f = 1/T (T = useful symbol time), so the spectrum of each subcarrier is zero at the centre of every other subcarrier and the subcarriers can overlap without interference. Long symbols make OFDM tolerant to multipath fading.</p>
<p><b>Transmitter (draw the blocks).</b> Data bits &rarr; channel coding &rarr; <b>modulation</b> (QPSK / 16-QAM / 64-QAM) &rarr; <b>serial-to-parallel</b> conversion &rarr; <b>IFFT</b> (creates the time-domain OFDM symbol from the subcarrier values) &rarr; <b>add cyclic prefix</b> (a copy of the symbol's end placed in front, as a guard against inter-symbol interference) &rarr; parallel-to-serial &rarr; D/A converter &rarr; RF up-conversion and antenna.</p>
<p><b>Receiver.</b> RF down-conversion &rarr; A/D &rarr; <b>remove cyclic prefix</b> &rarr; serial-to-parallel &rarr; <b>FFT</b> &rarr; <b>one-tap equaliser</b> per subcarrier &rarr; demodulation &rarr; decoding &rarr; data.</p>
<p><b>OFDMA.</b> Orthogonal Frequency Division Multiple Access is the multi-user form of OFDM: the subcarriers are <b>divided into groups and different groups (or time slots) are assigned to different users</b>, according to their channel quality. The base station's transmitter maps each user's data to its own subcarriers before the IFFT; each user's receiver demodulates only its own subcarriers. Used in LTE downlink, Wi-Fi 6 and WiMAX.</p>
<p><b>Numerical (802.11a).</b> 20 MHz / 64 = 312.5 kHz spacing; T = 3.2 &micro;s; with 0.8 &micro;s prefix the symbol is 4 &micro;s; 48 data subcarriers &times; 6 bits &times; 3/4 / 4 &micro;s = 54 Mb/s.</p>
<p><b>Advantages:</b> robust to multipath, efficient spectrum, simple equalisation with FFT. <b>Disadvantages:</b> high PAPR, sensitive to frequency offset, cyclic prefix overhead.</p>""")]
},
"4": {
 "aids": [
  "<b>NFC facts</b>: 13.56 MHz, range up to about 4 cm, data rates 106, 212 and 424 kbit/s, standards ISO/IEC 14443 and 18092.",
  "<b>NFC modes R-P-C</b> = <b>R</b>eader / writer, <b>P</b>eer-to-peer, <b>C</b>ard emulation.",
  "<b>WAP stack top to bottom: WAE, WSP, WTP, WTLS, WDP</b> (Application environment, Session, Transaction, Security, Datagram). Sentence: <i>We Send Tiny Wireless Data</i>.",
  "<b>WAP model: Client &rarr; Gateway &rarr; Origin server</b>. The gateway encodes WML into compact binary and translates between WAP and HTTP.",
  "<b>LoRaWAN: E-G-N-A-J</b> = End device, Gateway, Network server, Application server (and Join server); classes <b>A</b> (uplink then two short receive windows, lowest power), <b>B</b> (scheduled windows), <b>C</b> (always listening)."],
 "sketch": [
  "<b>NFC (15 s)</b>: two small rectangles (phone and tag) very close with a wavy line between; write '13.56 MHz, 4 cm'.",
  "<b>WAP programming model (25 s)</b>: three boxes in a row: 'WAP client (micro-browser)', 'WAP gateway (encoder, protocol gateway)', 'Web server (WML / HTML, CGI)'; arrows labelled WSP/WTP on the left and HTTP on the right.",
  "<b>LoRaWAN (20 s)</b>: star: several end devices to gateways (LoRa radio) &rarr; network server &rarr; application server."],
 "answers": [
  ("What is NFC? What are the different characteristics of NFC?", "8-9 marks",
   """<p><b>Definition.</b> Near Field Communication is a <b>short-range wireless technology</b> that lets two devices exchange data when they are brought within about <b>4 cm</b> of each other. It works at <b>13.56 MHz</b> using magnetic induction (near-field coupling) and is based on RFID standards (ISO/IEC 14443 and 18092).</p>
<p><b>Working (draw).</b> One device is the <b>initiator</b> and creates a radio field; the other is the <b>target</b>. In <i>passive</i> mode the target is powered by the field of the initiator (a tag needs no battery); in <i>active</i> mode both devices generate a field in turn. Touching or tapping starts the connection in a fraction of a second, with no pairing.</p>
<p><b>Three modes.</b> <b>Reader / writer</b> (a phone reads a tag or poster), <b>peer-to-peer</b> (two phones exchange a contact or start Bluetooth / Wi-Fi), <b>card emulation</b> (a phone acts as a contactless card for payment or transit).</p>
<table><tr><th>Characteristic</th><th>Value</th></tr>
<tr><td>Frequency</td><td>13.56 MHz (ISM band)</td></tr>
<tr><td>Range</td><td>Up to about 4 cm (typically 1 to 4 cm)</td></tr>
<tr><td>Data rate</td><td>106, 212, 424 kbit/s</td></tr>
<tr><td>Set-up time</td><td>Less than 0.1 s</td></tr>
<tr><td>Power</td><td>Passive tags need no battery</td></tr>
<tr><td>Security</td><td>Very short range makes eavesdropping hard; secure element, encryption</td></tr>
<tr><td>Standards</td><td>ISO/IEC 14443, 18092, NFC Forum</td></tr></table>
<p><b>Applications:</b> contactless payment (Google Pay, Apple Pay, cards), ticketing, access control, smart posters, pairing devices. <b>Limits:</b> low data rate and very short range. <b>Example:</b> a 1 KB business card (8192 bits) at 424 kbit/s takes 19.3 ms.</p>"""),
  ("What is WAP? Explain the WAP programming model", "9 marks",
   """<p><b>WAP.</b> The Wireless Application Protocol is an open standard (WAP Forum) that lets <b>mobile devices with small screens, low power and low-bandwidth links access web-style content</b> and services.</p>
<p><b>Programming model (draw three blocks).</b> It follows the <b>client-gateway-server</b> model, similar to the web but with a gateway in the middle.</p>
<p>(1) <b>WAP client</b>: a mobile phone with a <b>micro-browser</b>; it sends encoded requests using the WAP protocols (WSP over WTP) and shows content written in <b>WML</b> (Wireless Markup Language) with <b>WMLScript</b> for client-side logic. (2) <b>WAP gateway (proxy)</b>: it receives the WAP request, <b>decodes</b> it and converts it into a normal <b>HTTP request</b> to the web server; it also <b>encodes the WML response</b> into a compact binary form, compiles WMLScript and sends it to the phone. It reduces the size of the data sent over the slow wireless link. (3) <b>Origin (web) server</b>: holds the WML / HTML content or generates it dynamically with CGI, servlets or PHP.</p>
<p><b>Working.</b> Request: client &rarr; gateway (WAP protocols) &rarr; HTTP &rarr; server. Response: server &rarr; WML / HTML &rarr; gateway (encode, compress) &rarr; client. Content is organised as <b>decks of cards</b> (several screens delivered in one request). <b>Push model</b> and <b>WTA</b> (telephony services) are extras.</p>
<p><b>Protocol stack (top to bottom):</b> WAE, WSP, WTP, WTLS, WDP over bearers (SMS, GSM CSD, GPRS). <b>Numerical:</b> a 2 KB page at 9.6 kbit/s takes 1.7 s; compiled to 1 KB it takes 0.85 s.</p>
<p><b>Advantages:</b> low bandwidth use, device independence. <b>Disadvantages:</b> small screen, gateway security gap, replaced by mobile web and apps.</p>""")]
},
"5": {
 "aids": [
  "<b>Security goals: C-I-A + authentication</b> = Confidentiality, Integrity, Availability, authentication (and non-repudiation).",
  "<b>1G none, 2G one-way, 3G mutual, 4G mutual + IP threats.</b> 1G: no security (analogue, cloning, eavesdropping); 2G: only the network authenticates the phone (fake base station possible); 3G: mutual authentication (AKA) and integrity; 4G: stronger keys, all-IP attacks.",
  "<b>GSM algorithms</b>: <b>A3</b> authentication, <b>A8</b> key generation, <b>A5</b> encryption (A5/1, A5/2, A5/3). Challenge-response with RAND, SRES, K<sub>c</sub>; the SIM holds K<sub>i</sub>.",
  "<b>GSM weaknesses</b>: one-way authentication, weak A5/1 and A5/2, no integrity protection, effective key of about 54 bits, IMSI sent in the clear.",
  "<b>3G adds</b>: mutual authentication, 128-bit keys (CK and IK), integrity (f9) and a sequence number SQN against replay."],
 "sketch": [
  "<b>GSM authentication (30 s)</b>: three vertical lines MS (SIM), BTS / network, AuC / HLR. Arrows: request &rarr; RAND from the network &rarr; SIM computes SRES with K<sub>i</sub> (A3) and K<sub>c</sub> (A8) &rarr; network compares SRES &rarr; encryption with A5.",
  "<b>Generation table (20 s)</b>: four rows 1G to 4G and three columns (authentication, encryption, main weakness)."],
 "answers": [
  ("What is security? What are the different security issues in 1G, 2G, 3G and 4G?", "9 marks",
   """<p><b>Security</b> in wireless communication means protecting information and the network from unauthorised access, interception, modification and disruption. Its goals are <b>confidentiality</b> (only the right party reads), <b>integrity</b> (data is not altered), <b>availability</b> (the service works), <b>authentication</b> (who you are) and non-repudiation. The radio channel is open to anyone, so wireless networks are easier to attack than wired ones.</p>
<table><tr><th>Generation</th><th>Security features</th><th>Main issues</th></tr>
<tr><td><b>1G</b> (analogue, AMPS)</td><td>None (only a mobile number and serial number)</td><td>Eavesdropping with a scanner, <b>cloning</b> of the ID, fraud, no encryption</td></tr>
<tr><td><b>2G</b> (GSM)</td><td>SIM-based <b>authentication</b> (A3, A8) and <b>encryption</b> (A5) of the radio link</td><td><b>One-way</b> authentication so a <b>fake base station</b> (IMSI catcher) works; weak A5/1 and A5/2; no integrity; SMS in the clear; only the radio link is encrypted</td></tr>
<tr><td><b>3G</b> (UMTS)</td><td><b>Mutual</b> authentication and key agreement (AKA), 128-bit keys, <b>integrity</b> protection of signalling, sequence numbers against replay</td><td>Weaknesses in the fall-back to 2G, SS7 signalling attacks, IMSI exposure, denial of service</td></tr>
<tr><td><b>4G</b> (LTE)</td><td>EPS-AKA, separate keys for access and non-access layers, AES / SNOW 3G / ZUC, IPsec in the core</td><td>All-IP exposes it to <b>internet attacks</b> (DoS, malware, IP spoofing), Diameter signalling attacks, downgrade to 2G / 3G, location tracking</td></tr></table>
<p><b>Trend:</b> from no security to mutual authentication, integrity and stronger algorithms; each generation fixed some problems and added new ones. Draw the four-row table or the figure of generations; end with remedies (strong cryptography, VPN, updates, mutual authentication).</p>"""),
  ("Explain the security issues and challenges in GSM", "9 marks",
   """<p><b>GSM security mechanism (draw).</b> The subscriber is identified by the <b>IMSI</b> and a secret key <b>K<sub>i</sub></b> stored in the SIM and in the network's Authentication Centre. (1) <b>Authentication (A3):</b> the network sends a random challenge <b>RAND</b>; the SIM computes the response <b>SRES</b> from RAND and K<sub>i</sub>; the network compares it with its own value. (2) <b>Key generation (A8):</b> the SIM and the network compute a 64-bit cipher key <b>K<sub>c</sub></b> from RAND and K<sub>i</sub>. (3) <b>Encryption (A5/1, A5/2, A5/3):</b> the radio data between the phone and the base station is encrypted with K<sub>c</sub>. A temporary identity (TMSI) hides the IMSI.</p>
<p><b>Issues and challenges.</b></p>
<table><tr><th>Security goal</th><th>Issue in GSM</th></tr>
<tr><td>Authentication</td><td><b>One-way only</b>: the network authenticates the phone but the phone does not authenticate the network, so a <b>fake base station</b> (IMSI catcher) can attract phones; SIM cloning in old COMP128 SIMs</td></tr>
<tr><td>Confidentiality</td><td>A5/1 is weak and can be broken with rainbow tables; A5/2 was deliberately weak; the effective key is about 54 bits (10 bits are zero); <b>only the radio link</b> is encrypted, not the core network; no end-to-end encryption</td></tr>
<tr><td>Integrity</td><td><b>No integrity protection</b> of signalling or data; messages can be modified</td></tr>
<tr><td>Privacy</td><td>IMSI sent in the clear in some cases; location tracking; SMS is unprotected</td></tr>
<tr><td>Availability</td><td>Jamming and denial-of-service; no protection of signalling (SS7) attacks</td></tr>
<tr><td>Other</td><td>Secrets are not protected in the operator network; roaming exposes keys; algorithms were kept secret (security by obscurity)</td></tr></table>
<p><b>Countermeasures.</b> Use A5/3 (KASUMI) or move to 3G / 4G with mutual authentication, disable 2G fall-back, end-to-end encryption in apps, protect SS7 with firewalls, replace old SIMs.</p>
<p><b>Numerical.</b> K<sub>c</sub> has 64 bits but 10 are forced to zero: 2<sup>54</sup> = 1.8 &times; 10<sup>16</sup> keys, feasible to search, versus 2<sup>128</sup> = 3.4 &times; 10<sup>38</sup> in 3G.</p>""")]
},
"6": {
 "aids": [
  "<b>5G triangle E-U-M</b> = eMBB (speed), URLLC (low delay), mMTC (many devices). Targets: about 20 Gbit/s peak, 1 ms latency, 10<sup>6</sup> devices per km<sup>2</sup>.",
  "<b>5G NR numerology</b>: subcarrier spacing = 15 &times; 2<sup>&mu;</sup> kHz; slot = 1/2<sup>&mu;</sup> ms with 14 symbols. &mu; = 1 gives 30 kHz and 0.5 ms; 100 MHz at 30 kHz = 273 resource blocks.",
  "<b>5G network: UE &rarr; gNB &rarr; 5G Core (AMF, SMF, UPF)</b>; modes NSA (uses 4G core) and SA (own 5G core); slicing and edge computing.",
  "<b>STAR-RIS modes E-M-T</b> = <b>E</b>nergy splitting, <b>M</b>ode switching, <b>T</b>ime switching. A STAR surface <b>transmits and reflects at the same time</b> to cover both sides (360 degrees).",
  "<b>Quantum for 6G: computing, communication (QKD, BB84), sensing</b>; BB84 keeps about half the bits after sifting and rejects the key if the error rate is above about 11%."],
 "sketch": [
  "<b>5G architecture (25 s)</b>: UE &rarr; gNB (radio) &rarr; 5G Core box with three small boxes AMF, SMF, UPF &rarr; Data network; a separate small box 'MEC (edge)' beside the gNB.",
  "<b>STAR-RIS (20 s)</b>: a thin vertical surface in the middle; a signal arrow arriving from the left; one arrow reflected back to the left and one transmitted to the right; label 'user in front' and 'user behind'."],
 "answers": [
  ("Explain how 5G NR (New Radio) works along with its benefits", "9 marks",
   """<p><b>5G NR.</b> New Radio is the <b>air interface</b> of 5G, standardised by 3GPP (Release 15 onwards). It connects user equipment (UE) to the 5G base station (<b>gNB</b>) and is designed for three services: <b>eMBB</b> (very high speed), <b>URLLC</b> (ultra-reliable low latency) and <b>mMTC</b> (massive IoT).</p>
<p><b>Working (draw the architecture).</b> (1) The UE connects over the NR radio to the <b>gNB</b>. (2) NR uses <b>OFDM with flexible numerology</b>: subcarrier spacing 15 &times; 2<sup>&mu;</sup> kHz (15, 30, 60, 120 kHz), short slots and mini-slots for low latency. (3) It works in <b>sub-6 GHz</b> (wide coverage) and <b>millimetre-wave</b> (very high speed) bands. (4) <b>Massive MIMO and beamforming</b> create narrow beams that follow users. (5) <b>LDPC</b> codes for data and <b>polar</b> codes for control give efficient error correction. (6) The gNB connects to the <b>5G Core</b> (AMF for access and mobility, SMF for sessions, UPF for user data). (7) <b>Network slicing</b> creates virtual networks per service, and <b>edge computing (MEC)</b> puts servers near the user. Deployment can be <b>non-standalone</b> (with the 4G core) or <b>standalone</b>.</p>
<p><b>Numerical.</b> &mu; = 1: 30 kHz spacing, slot 0.5 ms; a 100 MHz carrier has 273 resource blocks &times; 12 = 3,276 subcarriers; with 256-QAM, 4 layers and code rate 0.75 the rate is about 2.2 Gbit/s.</p>
<p><b>Benefits.</b> Peak rate about 20 Gbit/s; latency about 1 ms; up to 10<sup>6</sup> devices per km<sup>2</sup>; better energy efficiency; network slicing; support for autonomous vehicles, remote surgery, AR / VR, smart cities and industry 4.0.</p>"""),
  ("Explain Simultaneous Transmission and Reflection (STAR) for 360 degree coverage in detail", "8 marks",
   """<p><b>Background.</b> A <b>reconfigurable intelligent surface (RIS)</b> is a thin surface of many low-cost passive elements whose phase can be controlled so that it reflects a signal in a chosen direction. A conventional reflecting-only RIS covers only users on <b>one side</b> (a half-space).</p>
<p><b>STAR-RIS.</b> A <b>Simultaneously Transmitting and Reflecting RIS</b> splits the incident signal at every element so that part is <b>reflected</b> to users in front and part is <b>transmitted (refracted)</b> through the surface to users behind it. Together this gives <b>360 degree coverage</b>, which is the aim of STAR. The reflected and transmitted signals are controlled separately by choosing the amplitude and phase of each element.</p>
<p><b>Operating protocols (draw).</b> (1) <b>Energy splitting (ES):</b> every element divides the incident power between reflection and transmission (for example 60 : 40); the sum is the incident power for a lossless ideal surface. (2) <b>Mode switching (MS):</b> each element is set either to full reflection or to full transmission, and the elements are divided into two groups. (3) <b>Time switching (TS):</b> all elements reflect for part of the time and transmit for the rest.</p>
<p><b>Advantages.</b> Full-space coverage, passive and low power (no RF chain), better coverage in blocked areas, cheaper than extra base stations, flexible deployment on glass windows and walls. <b>Challenges.</b> Channel estimation for many elements, optimisation of amplitude and phase, coupling between the reflected and transmitted signals, hardware limits.</p>
<p><b>Numerical.</b> Incident power 1 mW with a 60 : 40 split gives 0.6 mW transmitted to the user behind and 0.4 mW reflected to the user in front. With N = 100 aligned elements the gain grows as N<sup>2</sup> = 10<sup>4</sup>, which is 40 dB.</p>
<p><b>Applications:</b> indoor and outdoor coverage in 5G / 6G, smart buildings, vehicles, IoT.</p>""")]
}
}
