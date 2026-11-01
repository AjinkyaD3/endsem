DATA = {
"3": {
 "aids": [
  "<b>Precision = of what I got, how much is right. Recall = of what exists, how much I got.</b> P = |R<sub>a</sub>|/|A|, R = |R<sub>a</sub>|/|R|. Write the Venn diagram with R, A and R<sub>a</sub>.",
  "<b>User-oriented measures: C-N-R-R</b> = <b>C</b>overage, <b>N</b>ovelty, <b>R</b>elative recall, <b>R</b>ecall effort. They need the set U of relevant documents <i>known to the user</i>.",
  "<b>MRR = take the Reciprocal of the first relevant Rank, then Mean over queries.</b> If the first relevant document is at rank 4 the score is 1/4 = 0.25.",
  "<b>F is the harmonic mean</b> of P and R: F = 2PR/(P+R). The harmonic mean is pulled down by the smaller value, so a system cannot hide poor recall behind good precision.",
  "<b>E-measure safe wording</b>: E = 1 &minus; (1+b<sup>2</sup>)PR / (b<sup>2</sup>P + R); b sets the relative weight of precision and recall; <b>b = 1 gives E = 1 &minus; F</b>. (Books differ on which side b &gt; 1 favours, so state the formula and this line.)",
  "<b>NDCG</b> = DCG / ideal DCG; the discount is log<sub>2</sub>(i+1); always build the rank, rel, log<sub>2</sub>(i+1), rel/log table."],
 "sketch": [
  "<b>Venn diagram (20 s)</b>: two overlapping circles, left R (relevant), right A (answer set), the overlap R<sub>a</sub>; write the two formulas underneath.",
  "<b>Precision-recall curve (15 s)</b>: draw axes (recall across, precision up) and a curve that falls from top-left to bottom-right; mark 'few results: high P, low R' and 'all results: R = 1, low P'.",
  "<b>User-oriented sets (20 s)</b>: a big circle U (known relevant), a circle A (answer set) overlapping it; the overlap is R<sub>k</sub>, the part of A outside U is R<sub>u</sub>."],
 "answers": [
  ("Explain MRR and F-score measures used in performance evaluation of IR systems", "6-9 marks",
   """<p><b>Single-value measures</b> summarise performance in one number so that two systems can be compared easily.</p>
<p><b>1. Mean Reciprocal Rank (MRR).</b> For one query, the reciprocal rank is 1 / (rank of the first relevant document). MRR is the average over all queries: <b>MRR = (1/|Q|) &sum; 1/rank<sub>i</sub></b>. It suits tasks where the user needs one correct answer (question answering, navigational search). <i>Example:</i> for three queries the first relevant document appears at ranks 1, 3 and 2: MRR = (1 + 1/3 + 1/2)/3 = 0.61. <i>Limit:</i> it ignores everything after the first relevant result.</p>
<p><b>2. F-score (harmonic mean).</b> It combines precision P and recall R: <b>F = 2PR / (P + R)</b>. The harmonic mean is high only when both P and R are high. <i>Example:</i> P = 0.5, R = 0.25: F = 2(0.125)/0.75 = 0.33 (the arithmetic mean would wrongly give 0.375). The general form F<sub>&beta;</sub> = (1+&beta;<sup>2</sup>)PR / (&beta;<sup>2</sup>P + R) lets us weight one measure more. F lies between 0 and 1 and is 0 when either P or R is 0.</p>
<p><b>E-measure.</b> E = 1 &minus; (1+b<sup>2</sup>)PR / (b<sup>2</sup>P + R); b sets the relative weight of P and R, and b = 1 gives E = 1 &minus; F; lower E is better.</p>
<p><b>Comparison.</b> MRR looks at one position of the ranking; F looks at the whole retrieved set. Use MRR for single-answer needs and F when both finding all relevant items and avoiding junk matter.</p>"""),
  ("What are the user-oriented measures used in performance evaluation of IR systems?", "6-9 marks",
   """<p><b>Why.</b> Precision and recall assume that the set of relevant documents is the same for every user. User-oriented measures take into account what each <b>particular user already knows</b> and expects. They are coverage, novelty, relative recall and recall effort.</p>
<p><b>Notation.</b> R = relevant documents; A = answer set; U = relevant documents <b>known to the user</b>; R<sub>k</sub> = relevant documents <b>known</b> to the user that are retrieved (R<sub>k</sub> = A &cap; U); R<sub>u</sub> = relevant documents <b>unknown</b> to the user that are retrieved.</p>
<p><b>1. Coverage</b> = |R<sub>k</sub>| / |U|: the fraction of the relevant documents known to the user that the system found.</p>
<p><b>2. Novelty</b> = |R<sub>u</sub>| / (|R<sub>u</sub>| + |R<sub>k</sub>|): the fraction of the relevant documents retrieved that were new to the user.</p>
<p><b>3. Relative recall</b> = (relevant documents found) / (relevant documents the user expected to find).</p>
<p><b>4. Recall effort</b> = (relevant documents the user expected to find) / (documents the user had to examine to find them).</p>
<p><b>Example.</b> The user knows 10 relevant documents (|U| = 10). The system retrieves 6 of them and 4 new relevant ones: coverage = 6/10 = 60%, novelty = 4/(4+6) = 40%. High coverage shows the system finds what the user expects; high novelty shows it also finds new material. Draw the U and A circles with R<sub>k</sub> and R<sub>u</sub> labelled.</p>""")]
},
"4": {
 "aids": [
  "<b>Distributed IR = Partition, Select, Query, Merge.</b> A <b>broker</b> sits between the user and many collection servers: it picks the best sources, sends them the query, collects the results and merges them into one ranked list.",
  "<b>Multimedia IR has two paths</b>: an <b>offline path</b> (media &rarr; feature extraction &rarr; index) and an <b>online path</b> (query &rarr; features &rarr; similarity search &rarr; ranked results). Draw both.",
  "<b>GEMINI steps: D-F-L-I-S-C</b> = <b>D</b>istance function, <b>F</b>eature extraction (few numbers), <b>L</b>ower-bounding lemma, <b>I</b>ndex (spatial index), <b>S</b>earch (range query), <b>C</b>lean-up (remove false alarms). Keywords: 'no false dismissals'.",
  "<b>MULTOS has three structures</b>: Logical, Layout, Conceptual (L-L-C).",
  "<b>Two kinds of partitioning</b>: document partitioning (each server holds some documents) and term partitioning (each server holds some terms of the index)."],
 "sketch": [
  "<b>Distributed IR (25 s)</b>: one box 'User', one box 'Broker', three boxes 'Server 1 / 2 / 3' below it; arrows down for the query, arrows up for results; write 'merge' at the broker.",
  "<b>Multimedia IR (30 s)</b>: top row (offline): Media DB &rarr; Feature extraction &rarr; Index. Bottom row (online): Query &rarr; Features &rarr; Similarity search &rarr; Ranked results; an arrow from Index into Similarity search."],
 "answers": [
  ("What is multimedia IR? Explain its architecture", "8-9 marks",
   """<p><b>Definition.</b> Multimedia information retrieval is the retrieval of <b>non-textual or mixed media</b> (images, audio, video, graphics) using their <b>content</b> as well as their metadata. Since such data has no words to index, the system extracts <b>features</b> (colour histograms, texture, shape, MFCC for audio, key frames for video) and compares them by a distance measure.</p>
<p><b>Architecture (draw two paths).</b></p>
<p><b>Offline (indexing) path:</b> (1) the media collection is stored in a multimedia database; (2) a <b>feature extractor</b> computes a feature vector for every item; (3) the vectors are stored in a <b>multidimensional index</b> (R-tree, k-d tree) together with the metadata.</p>
<p><b>Online (query) path:</b> (1) the user gives a <b>query by example</b> (a picture, a sketch, a hummed tune) or a text query; (2) the same feature extractor converts it to a feature vector; (3) the <b>similarity search</b> finds the nearest vectors in the index using a distance (Euclidean, histogram intersection); (4) the <b>ranked results</b> are shown; (5) <b>relevance feedback</b> lets the user mark results to refine the query.</p>
<p><b>Issues:</b> the semantic gap (low-level features vs human meaning), high-dimensional indexing (the curse of dimensionality), the cost of feature extraction and subjective similarity. <b>GEMINI</b> reduces dimensions with a lower-bounding feature distance so that no true match is lost.</p>"""),
  ("What is distributed IR? Explain its architecture", "8-9 marks",
   """<p><b>Definition.</b> Distributed information retrieval searches <b>several independent, physically separate collections</b> and combines the results as if they were one. It is also called federated search; examples are a meta-search engine and a digital library over many publishers.</p>
<p><b>Architecture (draw the broker diagram).</b> A <b>client / user interface</b> sends the query to a <b>broker (mediator)</b>. The broker has four functions: (1) <b>source selection</b> (choose the collections most likely to hold relevant documents, using collection descriptions such as term statistics); (2) <b>query translation and dispatch</b> (send the query to the chosen servers, adapting it to each server's language); (3) <b>result collection</b>; (4) <b>result merging</b> (normalise the scores and build one ranked list, removing duplicates). Each <b>server</b> has its own index and search engine.</p>
<p><b>Key issues:</b> collection partitioning (document or term partitioning), source selection (CORI), query processing, score normalisation for merging, network delay and server failure.</p>
<p><b>Advantages:</b> scalability, fresh data (no copying), access to the hidden web, parallel search. <b>Disadvantages:</b> merging scores from different engines is hard, more network traffic, collections may not cooperate.</p>""")]
},
"5": {
 "aids": [
  "<b>Scraper recipe R-P-E-S</b> = <b>R</b>equest the page, <b>P</b>arse the HTML, <b>E</b>xtract the data, <b>S</b>tore it. Python: <i>requests.get()</i> then <i>BeautifulSoup(html, 'html.parser')</i> then <i>find_all()</i>.",
  "<b>Five methods to name</b>: get, status_code, text, find_all, get_text. Always add 'check robots.txt and the site's terms; scrape politely'.",
  "<b>Crawler parts</b>: <b>Frontier</b> (queue of URLs), <b>Fetcher</b>, <b>Parser</b>, <b>Duplicate check</b>, <b>Repository</b>, <b>Indexer</b>, <b>Query engine</b>. A new link goes back into the frontier.",
  "<b>PageRank in a sentence</b>: PR(p) = (1&minus;d)/N + d &sum; PR(q)/L(q); d = 0.85; a page is important if important pages link to it.",
  "<b>Request module returns a Response</b>; <b>Beautiful Soup turns text into a tree</b> that you search."],
 "sketch": [
  "<b>Crawler-indexer (30 s)</b>: boxes in a loop: URL Frontier &rarr; Fetcher &rarr; Parser &rarr; Repository &rarr; Indexer &rarr; Index; an arrow from the Parser back to the Frontier ('new links'); a Query engine box reading the Index.",
  "<b>Scraping flow (15 s)</b>: Website &rarr; requests.get &rarr; HTML &rarr; BeautifulSoup &rarr; Data &rarr; CSV / database."],
 "answers": [
  ("Write a short note on web scraping", "6-9 marks",
   """<p><b>Definition.</b> Web scraping is the <b>automatic extraction of data from web pages</b> by a program. The program downloads the HTML of a page, finds the required elements and saves the data in a structured form (CSV, JSON, database). It is used for price comparison, news and job aggregation, research data collection, and building datasets.</p>
<p><b>Steps (draw the flow).</b> (1) <b>Send an HTTP request</b> to the URL (requests library). (2) <b>Receive the HTML</b> response. (3) <b>Parse</b> it into a tree (Beautiful Soup, lxml). (4) <b>Locate and extract</b> the elements by tag, class or id (find, find_all, CSS selectors). (5) <b>Clean and store</b> the data. (6) Repeat for the next pages (pagination, links).</p>
<pre class="code">import requests
from bs4 import BeautifulSoup
r = requests.get("https://example.com/books")
if r.status_code == 200:
    soup = BeautifulSoup(r.text, "html.parser")
    for item in soup.find_all("h3"):
        print(item.get_text())</pre>
<p><b>Static and dynamic pages.</b> Static HTML can be scraped with requests and Beautiful Soup; pages built by JavaScript need a browser tool such as Selenium. <b>Ethics and law:</b> follow robots.txt, respect terms of service and copyright, limit the request rate, do not collect personal data. <b>Difficulties:</b> changing page layout, anti-bot protection, CAPTCHAs.</p>"""),
  ("Explain the crawler-indexer architecture with a diagram", "6 marks",
   """<p><b>Purpose.</b> A search engine has two main parts: a <b>crawler</b> that collects pages from the web and an <b>indexer</b> that makes them searchable. A <b>query engine</b> answers user queries from the index.</p>
<p><b>Components (draw the loop).</b> (1) <b>URL frontier</b>: the queue of URLs to visit, starting from seed URLs and ordered by priority. (2) <b>Fetcher (downloader)</b>: sends HTTP requests, obeys robots.txt and delays. (3) <b>Parser</b>: extracts text and the outgoing links. (4) <b>Duplicate and URL filter</b>: avoids visiting the same URL or near-identical content again; new links are added to the frontier. (5) <b>Repository</b>: stores the downloaded pages. (6) <b>Indexer</b>: tokenises text, removes stop words, stems, and builds the <b>inverted index</b> (term &rarr; list of documents). (7) <b>Ranking and query engine</b>: processes the user's query against the index and ranks the results using term weighting and link analysis (PageRank).</p>
<p><b>Working.</b> Seeds enter the frontier &rarr; the fetcher downloads &rarr; the parser extracts text and links &rarr; links return to the frontier and text goes to the repository &rarr; the indexer builds the index &rarr; the query engine searches it. <b>Issues:</b> scale, freshness (re-crawling), politeness, spam and duplicates.</p>""")]
},
"6": {
 "aids": [
  "<b>Content-based vs collaborative</b>: content = <i>what the item is</i> (needs item features, works for new items); collaborative = <i>who liked it</i> (needs user behaviour, suffers cold start).",
  "<b>Content-based recipe</b>: item vector (TF-IDF) &rarr; user profile (average of liked items) &rarr; cosine similarity &rarr; top-N.",
  "<b>Text-centric vs Data-centric XML</b>: text-centric = <b>documents</b> with markup (articles, books), ranked by relevance; data-centric = <b>database records</b> in XML (orders, customers), exact queries (XQuery / XPath).",
  "<b>XML retrieval keywords</b>: structural term &lang;context, term&rang;, context resemblance, element retrieval, nested elements.",
  "<b>Cosine similarity</b> = (a &middot; b) / (|a| |b|); range 0 to 1 for non-negative TF-IDF vectors."],
 "sketch": [
  "<b>Content-based recommender (25 s)</b>: boxes 'Items' &rarr; 'Item profiles (TF-IDF)'; 'User' &rarr; 'User profile'; both feed a 'Similarity' box &rarr; 'Recommended items'.",
  "<b>XML tree (20 s)</b>: draw a small tree: book &rarr; (title, chapter &rarr; (section, section)); label nodes with tags to show that results can be elements, not only whole documents."],
 "answers": [
  ("Explain content-based recommendation (of documents)", "8-9 marks",
   """<p><b>Definition.</b> A content-based recommender suggests items that are <b>similar in content to items the user liked before</b>. It uses the features of the items (words of a document, genre, author) and a profile of the user's interests.</p>
<p><b>Architecture (draw).</b> (1) <b>Item representation</b>: each document is converted to a feature vector, usually TF-IDF weights of its terms. (2) <b>User profile</b>: built from the documents the user read, rated or bought, for example the (weighted) average of their vectors. (3) <b>Matching</b>: the similarity between the user profile and each candidate document is computed, usually by the cosine measure cos(u, d) = (u &middot; d)/(|u||d|). (4) <b>Recommendation</b>: the top-N most similar unseen documents are shown. (5) <b>Feedback</b>: the user's reaction updates the profile.</p>
<p><b>Example.</b> A reader who liked three articles on 'machine learning' gets a profile with high weights for those terms and is recommended other articles with similar terms.</p>
<p><b>Advantages:</b> no need for other users' data, new items can be recommended at once, privacy, transparent reasons. <b>Disadvantages:</b> over-specialisation (no surprises), needs good content features, cannot judge quality or style, new users have no profile (cold start).</p>"""),
  ("Compare text-centric and data-centric XML retrieval", "8-9 marks",
   """<p><b>XML retrieval</b> deals with searching XML documents, where the structure (tags) is part of the information.</p>
<p><b>Text-centric XML</b> consists of <b>documents</b> in which the text matters and the markup adds structure: books, articles, manuals, web pages (for example the INEX collections). Queries are keywords, often with structural hints. The system returns <b>ranked elements</b> (a section, not always the whole document) by relevance, so it is an <b>information retrieval</b> problem: approximate matching, tf-idf, vector space model for XML.</p>
<p><b>Data-centric XML</b> consists of <b>structured data records</b> stored as XML for exchange: orders, invoices, product catalogues, configuration files. The order of elements usually does not matter. Queries are precise (XQuery, XPath), and the answer is an <b>exact match</b> with no ranking; it is a <b>database</b> problem.</p>
<table><tr><th>Point</th><th>Text-centric</th><th>Data-centric</th></tr>
<tr><td>Content</td><td>Natural-language text with markup</td><td>Records with typed fields</td></tr>
<tr><td>Query</td><td>Keywords (and structure hints)</td><td>XQuery / XPath</td></tr>
<tr><td>Matching</td><td>Approximate, ranked by relevance</td><td>Exact, unranked</td></tr>
<tr><td>Result</td><td>Best elements (sections, passages)</td><td>All records satisfying the condition</td></tr>
<tr><td>Field</td><td>Information retrieval</td><td>Databases</td></tr>
<tr><td>Example</td><td>Journal articles, books</td><td>Invoices, product catalogue</td></tr></table>""")]
}
}
