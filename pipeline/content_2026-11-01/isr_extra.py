EXTRA = {
"3": {
 "aids": ["<b>Ranked-list problems:</b> if the underlining of relevant documents in your question paper is faint, read the relevant documents from the set R<sub>q</sub> by <b>set membership</b> (a retrieved document is relevant if it is in R<sub>q</sub>). Always state the assumption you used."],
 "answers": [
  ("Explain DCG and NDCG with an example", "6-9 marks",
   """<p><b>Why.</b> Precision and recall treat relevance as yes / no and ignore the <b>position</b> of a document in the ranking. DCG (Discounted Cumulative Gain) uses <b>graded relevance</b> (0, 1, 2, 3...) and <b>discounts</b> documents that appear lower, because users read the top results first.</p>
<p><b>Formulas.</b> Cumulative gain CG<sub>p</sub> = &sum; rel<sub>i</sub>. <b>DCG<sub>p</sub> = rel<sub>1</sub> + &sum;<sub>i=2..p</sub> rel<sub>i</sub> / log<sub>2</sub>(i)</b> (a common variant uses rel<sub>i</sub> / log<sub>2</sub>(i+1), or the gain 2<sup>rel</sup> &minus; 1). The <b>ideal DCG (IDCG)</b> is the DCG of the best possible order (documents sorted by relevance). <b>NDCG<sub>p</sub> = DCG<sub>p</sub> / IDCG<sub>p</sub></b>, between 0 and 1, so queries can be averaged.</p>
<p><b>Example.</b> The system returns relevance grades [3, 2, 3, 0, 1]. DCG = 3 + 2/1 + 3/1.585 + 0/2 + 1/2.322 = 3 + 2 + 1.893 + 0 + 0.431 = <b>7.32</b>. The ideal order [3, 3, 2, 1, 0] gives IDCG = 3 + 3/1 + 2/1.585 + 1/2 + 0 = 3 + 3 + 1.262 + 0.5 = <b>7.76</b>. NDCG = 7.32 / 7.76 = <b>0.94</b>.</p>
<p><b>Table to draw:</b> rank, rel, log<sub>2</sub>(rank), rel/log<sub>2</sub>(rank), running DCG. <b>Advantages:</b> graded relevance, position-aware, normalised. <b>Limits:</b> needs graded judgements, the ideal ranking must be known, the choice of discount is arbitrary. <b>Use:</b> web search and recommender evaluation.</p>""")]
},
"4": {
 "aids": [],
 "answers": [
  ("Explain the GEMINI approach for multimedia IR", "8-9 marks",
   """<p><b>GEMINI</b> (GEneric Multimedia INdexIng, Faloutsos et al.) is a general method for <b>fast similarity search</b> over multimedia objects (images, time series, audio) using a <b>multidimensional index</b>, without missing any true match.</p>
<p><b>Problem.</b> Comparing a query with every object using the exact distance D<sub>obj</sub> (for example a colour-histogram quadratic form) is slow, and spatial indexes work well only in few dimensions.</p>
<p><b>Steps (D-F-L-I-S-C).</b> (1) <b>Distance:</b> choose the exact object distance D<sub>obj</sub> that expresses similarity. (2) <b>Feature extraction:</b> map every object to a short feature vector F(x) of a few numbers (for example the first 3 DFT coefficients, or the average colour). (3) <b>Lower-bounding:</b> prove that the feature distance never exceeds the true distance, D<sub>feature</sub>(F(x), F(y)) &le; D<sub>obj</sub>(x, y) (the <b>lower-bounding lemma</b>). (4) <b>Index:</b> store the feature vectors in a spatial index (R-tree). (5) <b>Search:</b> a range query with radius &epsilon; on the index returns candidates (the 'quick-and-dirty' test). (6) <b>Clean-up:</b> compute the exact D<sub>obj</sub> for each candidate and discard the <b>false alarms</b>.</p>
<p><b>Guarantee.</b> Because of lower-bounding there are <b>no false dismissals</b>; false alarms are removed in the clean-up step. <b>Examples:</b> time series with DFT features, colour images with average colour. <b>Draw:</b> objects &rarr; feature extraction &rarr; R-tree &rarr; candidates &rarr; exact check &rarr; answer.</p>"""),
  ("Explain MULTOS (Multimedia Office Server) and its data model", "8-9 marks",
   """<p><b>MULTOS (MULTimedia Office Server)</b> was developed in the European ESPRIT programme as a <b>server for multimedia office documents</b> (letters, memos, reports containing text, images, graphics and voice). It stores, classifies and retrieves such documents by their <b>structure and content</b>.</p>
<p><b>Architecture.</b> A client-server system: users and applications send requests to the <b>MULTOS server</b>, which has a document store (including image and voice parts), a <b>query processor</b> that combines attribute, text and image conditions, and indexes (such as signature files for text). Documents are classified by types.</p>
<p><b>Data model: three structures.</b> (1) <b>Logical structure:</b> the document as a hierarchy of parts (letter &rarr; sender, receiver, body &rarr; paragraphs, figures). (2) <b>Layout structure:</b> how the document is presented (pages, frames, columns). (3) <b>Conceptual structure:</b> the <b>type</b> of the document and its attributes in an object-oriented <b>type hierarchy</b>, for example Generic_Letter &rarr; Business_Letter &rarr; Personal_Letter, with inheritance of attributes. Remember: <b>Logical, Layout, Conceptual</b>.</p>
<p><b>Query example (illustrative syntax).</b> FIND DOCUMENTS WHERE type = Business_Letter AND text CONTAINS "invoice" AND image SIMILAR TO &lt;sample&gt;. <b>Features:</b> content-based retrieval of text and images, similarity ranking, classification by type, support for different media in one document. Draw the architecture and the type hierarchy.</p>""")]
},
"6": {
 "aids": [],
 "answers": [
  ("Differentiate collaborative filtering and content-based filtering", "8 marks",
   """<p><b>Content-based filtering</b> recommends items <b>similar to those the user liked</b>, using the item's own features (keywords, genre). <b>Collaborative filtering</b> recommends items liked by <b>users with similar tastes</b>, using only the user-item rating matrix.</p>
<table><tr><th>Point</th><th>Collaborative filtering</th><th>Content-based filtering</th></tr>
<tr><td>Basis</td><td>Behaviour of similar users (ratings)</td><td>Features of items and the user's own profile</td></tr>
<tr><td>Data needed</td><td>User-item rating matrix of many users</td><td>Item descriptions; the target user's history only</td></tr>
<tr><td>Similarity between</td><td>Users (or items) by ratings</td><td>User profile and item content (cosine of TF-IDF)</td></tr>
<tr><td>New user (cold start)</td><td>Problem: no ratings</td><td>Problem: no profile</td></tr>
<tr><td>New item</td><td>Problem: nobody rated it</td><td>No problem: features are known</td></tr>
<tr><td>Serendipity</td><td>High: finds surprising items</td><td>Low: over-specialised</td></tr>
<tr><td>Item features required</td><td>No</td><td>Yes</td></tr>
<tr><td>Other issues</td><td>Sparsity, scalability, popularity bias</td><td>Limited feature quality, filter bubble</td></tr>
<tr><td>Example</td><td>'Customers who bought this also bought'</td><td>'More articles like this one'</td></tr></table>
<p><b>Formulas.</b> Collaborative prediction: r&#770;(a,i) = r&#772;<sub>a</sub> + &sum; sim(a,b)(r<sub>b,i</sub> &minus; r&#772;<sub>b</sub>) / &sum; |sim(a,b)|. Content-based score: cos(u, d) = (u &middot; d)/(|u||d|). <b>Hybrid</b> systems combine both. Draw the two small diagrams from the notes.</p>""")]
}
}
