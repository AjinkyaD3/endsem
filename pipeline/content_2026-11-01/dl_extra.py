EXTRA = {
"3": {
 "aids": ["<b>RNN is a special case of RvNN</b>: a recurrent network is a recursive network whose tree is a straight chain. Say this line in every 'difference' answer."],
 "answers": [
  ("What is a Recursive Neural Network? How is it different from a Recurrent Neural Network?", "8-9 marks",
   """<p><b>Recursive neural network (RvNN).</b> An RvNN applies the <b>same set of weights recursively over a tree-structured input</b>. The leaves hold the inputs (for example word vectors) and every parent node is computed from its children: <b>p = tanh(W[c<sub>1</sub>; c<sub>2</sub>] + b)</b>. The vector at the root represents the whole structure (a sentence, a parse tree, a scene graph). Variants: recursive autoencoder, matrix-vector RNN, recursive neural tensor network (RNTN), Tree-LSTM. <b>Uses:</b> sentence parsing, sentiment analysis with a parse tree (Stanford sentiment treebank), image scene parsing.</p>
<p><b>Recurrent neural network (RNN).</b> An RNN applies the same weights <b>along a sequence in time</b>: h<sub>t</sub> = tanh(W<sub>xh</sub>x<sub>t</sub> + W<sub>hh</sub>h<sub>t-1</sub> + b); its structure is a <b>chain</b>.</p>
<table><tr><th>Point</th><th>Recurrent (RNN)</th><th>Recursive (RvNN)</th></tr>
<tr><td>Structure of input</td><td>Sequence (chain)</td><td>Tree / hierarchy</td></tr>
<tr><td>Weight sharing</td><td>Same weights at every time step</td><td>Same weights at every tree node</td></tr>
<tr><td>Depth</td><td>Equals the sequence length</td><td>Equals the tree height (often log n)</td></tr>
<tr><td>Captures</td><td>Order and time dependence</td><td>Hierarchical, compositional meaning</td></tr>
<tr><td>Needs</td><td>Only the sequence</td><td>A tree (a parser) for each input</td></tr>
<tr><td>Training</td><td>Back-propagation through time</td><td>Back-propagation through structure</td></tr>
<tr><td>Relation</td><td colspan="2">An RNN is a special case of an RvNN in which the tree is a linear chain</td></tr></table>
<p>Draw a small tree (two leaves, one parent, one root) next to a chain. Mnemonic: Recurrent = Row, Recursive = Root.</p>"""),
  ("Differentiate between a Feed-Forward Neural Network and a Recurrent Neural Network", "9 marks",
   """<p><b>FFNN.</b> Information moves in <b>one direction</b> from input to hidden layers to output; there are no loops; each input is processed <b>independently</b> and has a fixed size. <b>RNN.</b> The hidden layer has a <b>feedback loop</b>; the hidden state from the previous step is an input to the current step, so the network has <b>memory</b> and handles <b>sequences of any length</b>.</p>
<table><tr><th>Point</th><th>Feed-forward NN</th><th>Recurrent NN</th></tr>
<tr><td>Connections</td><td>Forward only, no cycle</td><td>Contains a loop (feedback)</td></tr>
<tr><td>Memory</td><td>None; output depends on the current input only</td><td>Hidden state remembers past inputs</td></tr>
<tr><td>Input size</td><td>Fixed</td><td>Variable-length sequences</td></tr>
<tr><td>Weights</td><td>Different weights in each layer</td><td>Same weights shared across time steps</td></tr>
<tr><td>Training</td><td>Back-propagation</td><td>Back-propagation through time (BPTT)</td></tr>
<tr><td>Typical problems</td><td>Over-fitting; none specific</td><td>Vanishing and exploding gradients</td></tr>
<tr><td>Data</td><td>Images (flattened), tabular data</td><td>Text, speech, time series</td></tr>
<tr><td>Examples</td><td>MLP, CNN classifier</td><td>RNN, LSTM, GRU</td></tr></table>
<p><b>Equations.</b> FFNN: y = f(Wx + b). RNN: h<sub>t</sub> = tanh(W<sub>xh</sub>x<sub>t</sub> + W<sub>hh</sub>h<sub>t-1</sub> + b), y<sub>t</sub> = W<sub>hy</sub>h<sub>t</sub>. An RNN unrolled over T steps looks like a T-layer FFNN with shared weights. Draw both diagrams side by side.</p>"""),
  ("Explain the sequence-to-sequence (encoder-decoder) architecture", "8-9 marks",
   """<p><b>Definition.</b> A sequence-to-sequence (seq2seq) model maps an <b>input sequence to an output sequence of a different length</b> (translation, summarisation, chatbots). It has two RNNs (usually LSTM or GRU) joined by a vector.</p>
<p><b>Architecture (draw two boxes).</b> (1) The <b>encoder</b> reads the input x<sub>1</sub>...x<sub>T</sub> one element at a time and updates its hidden state; the final hidden state is the <b>context vector c</b>, a fixed-size summary of the input. (2) The <b>decoder</b> starts from c and generates the output y<sub>1</sub>...y<sub>T'</sub> one element at a time, each step using its previous output and state: s<sub>t</sub> = f(s<sub>t-1</sub>, y<sub>t-1</sub>, c), and a softmax gives P(y<sub>t</sub> | y<sub>&lt;t</sub>, x). Special tokens &lt;start&gt; and &lt;end&gt; mark the output. During training <b>teacher forcing</b> feeds the true previous word.</p>
<p><b>Loss.</b> The sum of the cross-entropy over the output steps, L = &minus; &sum;<sub>t</sub> log P(y<sub>t</sub><sup>*</sup>).</p>
<p><b>Limitation and remedy.</b> A single fixed vector must hold the whole input, which loses information for long sentences. <b>Attention</b> lets the decoder look at all encoder states at every step and is the basis of Transformers.</p>
<p><b>Applications:</b> machine translation, text summarisation, speech recognition, image captioning (a CNN encoder with an RNN decoder), question answering. <b>Note:</b> the same encoder-decoder pattern also appears as autoencoders in Unit 4 (Topic 4.1).</p>""")]
},
"5": {
 "aids": ["<b>Greedy = one layer at a time</b>: pre-train layer 1, freeze it, pre-train layer 2 on its output, and so on; then fine-tune all layers with labels."],
 "answers": [
  ("Explain greedy layer-wise pre-training", "9 marks",
   """<p><b>Definition.</b> Greedy layer-wise pre-training trains a deep network <b>one layer at a time</b>, each layer learning to represent the output of the layer below, usually <b>without labels</b> (unsupervised). The result is used to <b>initialise</b> the weights of a deep network, which is then fine-tuned with labelled data. It was introduced by Hinton et al. (2006, deep belief networks) and Bengio et al. (2007, stacked autoencoders) when deep networks were hard to train.</p>
<p><b>Steps (draw).</b> (1) Train the first layer (an autoencoder or a restricted Boltzmann machine) to reconstruct the input; keep its encoder. (2) Feed the data through the trained layer to get the hidden representation h<sub>1</sub>. (3) Train a second layer to reconstruct h<sub>1</sub>; keep its encoder. (4) Repeat for the required number of layers. (5) <b>Stack</b> the encoders and add an output layer. (6) <b>Fine-tune</b> the whole network with back-propagation using the labelled data.</p>
<p><b>Why it helps.</b> It gives a good starting point for the weights (avoiding poor local minima and vanishing gradients), acts as a <b>regulariser</b>, and uses large amounts of unlabelled data. It is 'greedy' because each layer is optimised on its own, not jointly.</p>
<p><b>Types:</b> unsupervised pre-training (autoencoders, RBMs) and supervised layer-wise training. <b>Today</b> ReLU, good initialisation (He, Xavier), batch normalisation and residual connections have made it rarely necessary, but it is still used when labels are few. <b>Disadvantages:</b> slow, two stages, layers are not optimised together.</p>"""),
  ("Explain domain adaptation and categorise its methods", "5-9 marks",
   """<p><b>Definition.</b> Domain adaptation is a form of transfer learning in which the <b>task is the same</b> (for example classifying product reviews) but the <b>data distribution differs</b> between the <b>source domain</b> (labelled, for example book reviews) and the <b>target domain</b> (little or no labels, for example electronics reviews): P<sub>S</sub>(X) &ne; P<sub>T</sub>(X). A model trained on the source performs badly on the target because of this <b>domain shift</b>; adaptation reduces it.</p>
<p><b>Categories (by the feature space).</b> <b>Homogeneous DA:</b> source and target have the <b>same feature space</b> and differ only in distribution (reviews of two products, both bag-of-words). <b>Heterogeneous DA:</b> the feature spaces <b>differ</b> (images vs text, or different sensors); a mapping between the spaces is learned.</p>
<p><b>Other division (by target labels):</b> supervised (a few target labels), semi-supervised, and unsupervised DA (no target labels).</p>
<p><b>Methods.</b> (1) <b>Instance re-weighting</b> (give source samples that look like the target a higher weight). (2) <b>Feature alignment</b> (learn a common space; match statistics such as MMD, CORAL). (3) <b>Adversarial</b> (DANN: a domain classifier is fooled by the feature extractor through a gradient-reversal layer). (4) <b>Fine-tuning</b> and self-training with pseudo-labels.</p>
<p><b>Domain adaptation vs transfer learning.</b> Transfer learning is the broader idea (the task may also change); domain adaptation keeps the task and changes the domain. Draw two shifted blobs with an 'align' arrow.</p>""")]
},
"6": {
 "aids": ["<b>Why RNN for text</b>: language is a sequence, so the model needs <b>memory and variable length</b>; a CNN sees only a fixed window (n-grams). <b>Centrality: Degree = popularity, Closeness = reach, Betweenness = bridge, Eigenvector = well-connected friends.</b>"],
 "answers": [
  ("State the applications of NLP. Why is an RNN preferred over a CNN for NLP? State the NLP tasks where RNN is used", "9 marks",
   """<p><b>Applications of NLP.</b> Machine translation, sentiment analysis, chatbots and virtual assistants, question answering, text summarisation, spam detection, speech-to-text, named-entity recognition, information extraction, search and recommendation, text generation.</p>
<p><b>Why RNN is preferred to CNN.</b> (1) Text is a <b>sequence</b> whose meaning depends on word order and on words far apart; an RNN carries a <b>hidden-state memory</b> across the whole sentence, a CNN sees only a <b>fixed window</b> (n-gram) at a time. (2) RNNs handle <b>variable-length</b> input naturally with shared weights. (3) They can generate output one word at a time (language modelling, translation). (4) LSTM / GRU capture <b>long-term dependencies</b>. A CNN is still useful for short-text classification because it is fast and parallel (max-over-time pooling of n-gram filters), but it cannot model long order dependencies well.</p>
<p><b>NLP tasks where RNN is used.</b> Language modelling and text generation; machine translation (encoder-decoder); sentiment classification (many-to-one); part-of-speech tagging and named-entity recognition (BiLSTM-CRF, many-to-many); speech recognition and text-to-speech; question answering and chatbots; image captioning (one-to-many); text summarisation.</p>
<p>Draw the CNN framework (embeddings &rarr; convolution &rarr; max pooling &rarr; softmax) and the RNN framework (embeddings &rarr; BiLSTM &rarr; output) side by side. <b>Today</b> Transformers have replaced RNNs for most NLP tasks, but the syllabus asks for CNN and RNN frameworks.</p>"""),
  ("State and explain the different centrality measures used in social network analysis", "9 marks",
   """<p><b>Centrality</b> measures how <b>important or influential a node</b> is in a network (a person in a social network). Let the graph have n nodes. Example graph: edges A&ndash;B, A&ndash;C, A&ndash;D, D&ndash;E.</p>
<p><b>1. Degree centrality</b> = number of links of a node, C<sub>D</sub>(v) = deg(v) (normalised: deg/(n&minus;1)). A: 3, D: 2, B, C, E: 1. It shows popularity.</p>
<p><b>2. Closeness centrality</b> = the inverse of the total shortest-path distance to all other nodes: C<sub>C</sub>(v) = (n&minus;1) / &sum;<sub>u</sub> d(v, u) (the plain form is 1 / &sum; d). A: distances 1 + 1 + 1 + 2 = 5, so 4/5 = <b>0.80</b>; E: 1 + 2 + 3 + 3 = 9, so 4/9 = <b>0.44</b>. It shows how fast a node can reach everyone.</p>
<p><b>3. Betweenness centrality</b> = the number of shortest paths between other pairs of nodes that pass through v, C<sub>B</sub>(v) = &sum; &sigma;<sub>st</sub>(v)/&sigma;<sub>st</sub>. A lies on the paths B&ndash;C, B&ndash;D, B&ndash;E, C&ndash;D, C&ndash;E: <b>5</b>; D lies on A&ndash;E, B&ndash;E, C&ndash;E: <b>3</b>; others 0. It shows <b>bridges and brokers</b>.</p>
<p><b>4. Eigenvector centrality</b> = a node is important if it is linked to important nodes: &lambda;x = Ax (the principal eigenvector of the adjacency matrix). <b>PageRank</b> is a variant with damping. It shows influence through well-connected friends.</p>
<p><b>Use.</b> Finding influencers, spreading information, detecting key nodes in networks; graph neural networks learn such features automatically. Draw the five-node graph and write the table of values.</p>""")]
}
}
