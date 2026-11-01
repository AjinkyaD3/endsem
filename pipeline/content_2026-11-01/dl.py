DATA = {
"3": {
 "aids": [
  "<b>LSTM gates: F-I-O</b> = <b>F</b>orget (what to throw away), <b>I</b>nput (what to write), <b>O</b>utput (what to show). Gates use <b>sigmoid</b> (a 0-to-1 valve); the candidate value and the output squashing use <b>tanh</b> (&minus;1 to 1).",
  "<b>Recurrent = Row, Recursive = Root</b>: a recurrent network runs along a <b>row</b> (a chain over time); a recursive network is built on a <b>root</b> (a tree). Write RvNN for recursive and RNN for recurrent so the two are never mixed.",
  "<b>Four RNN types by shape: 1-1, 1-N, N-1, N-N</b> = image classification, image captioning, sentiment analysis, machine translation / tagging. Say the example in the same breath as the type.",
  "<b>Vanishing gradient in one line</b>: many numbers below 1 multiplied together (for example 0.25 ten times is about one millionth) so early time steps get almost no learning signal; LSTM's additive cell state fixes it.",
  "<b>Weight sharing + hidden state + BPTT</b>: examiners look for these three terms in every RNN answer.",
  "<b>LSTM has 3 gates, GRU has 2</b> (reset and update). Never write 'LSTM has two gates'."],
 "sketch": [
  "<b>RNN (20 s)</b>: draw one circle with a loop arrow, write 'unfold =' and then three circles in a row h<sub>t-1</sub> &rarr; h<sub>t</sub> &rarr; h<sub>t+1</sub>, with x below and y above each circle.",
  "<b>LSTM cell (30 s)</b>: draw a long horizontal line across the top (cell state C), three small boxes below it marked &sigma; &sigma; &sigma; with a tanh box, and put &times; and + circles on the top line. Label f, i, o.",
  "<b>Seq2seq (15 s)</b>: two rectangles side by side, 'Encoder' and 'Decoder', joined by an arrow labelled 'context vector'."],
 "answers": [
  ("What is a Recurrent Neural Network (RNN)? Draw and explain a simple RNN and explain four types of RNN", "8-9 marks",
   """<p><b>Definition.</b> A recurrent neural network is a neural network with a loop: the output of the hidden layer at one time step is fed back as an input at the next step. This hidden state acts as a <b>memory</b> of the sequence seen so far, so an RNN can process sequences of any length (text, speech, time series) one element at a time using the <b>same weights at every step</b> (weight sharing).</p>
<p><b>Simple RNN (draw folded and unrolled).</b> At time t: h<sub>t</sub> = tanh(W<sub>xh</sub> x<sub>t</sub> + W<sub>hh</sub> h<sub>t-1</sub> + b<sub>h</sub>) and y<sub>t</sub> = W<sub>hy</sub> h<sub>t</sub> + b<sub>y</sub>. The unrolled picture shows one cell repeated for every time step. Training uses back-propagation through time (BPTT).</p>
<p><b>Four types.</b> (1) <b>One-to-one</b>: one input, one output (ordinary image classification). (2) <b>One-to-many</b>: one input, a sequence out (image captioning). (3) <b>Many-to-one</b>: a sequence in, one output (sentiment analysis of a review). (4) <b>Many-to-many</b>: a sequence in, a sequence out; equal lengths for tagging each word with its part of speech, different lengths for machine translation (encoder-decoder). Draw four small diagrams with circles for input, hidden and output.</p>
<p><b>Limitation.</b> Simple RNNs suffer from vanishing gradients and forget long-range information; LSTM and GRU are the remedy.</p>"""),
  ("Explain the architecture of LSTM with a neat diagram. Explain its gates", "8-9 marks",
   """<p><b>Definition.</b> Long Short-Term Memory (Hochreiter and Schmidhuber, 1997; forget gate added by Gers et al., 2000) is a recurrent network whose cell has a <b>cell state C<sub>t</sub></b> that runs along the top like a conveyor belt, and <b>three gates</b> that control what is removed, added and shown. It was designed to solve the vanishing-gradient problem and learn long-term dependencies.</p>
<p><b>Equations</b> (draw the cell with these labelled):</p>
<p>Forget gate f<sub>t</sub> = &sigma;(W<sub>f</sub>[h<sub>t-1</sub>, x<sub>t</sub>] + b<sub>f</sub>); input gate i<sub>t</sub> = &sigma;(W<sub>i</sub>[h<sub>t-1</sub>, x<sub>t</sub>] + b<sub>i</sub>); candidate C&#771;<sub>t</sub> = tanh(W<sub>C</sub>[h<sub>t-1</sub>, x<sub>t</sub>] + b<sub>C</sub>); cell update C<sub>t</sub> = f<sub>t</sub> &odot; C<sub>t-1</sub> + i<sub>t</sub> &odot; C&#771;<sub>t</sub>; output gate o<sub>t</sub> = &sigma;(W<sub>o</sub>[h<sub>t-1</sub>, x<sub>t</sub>] + b<sub>o</sub>); hidden state h<sub>t</sub> = o<sub>t</sub> &odot; tanh(C<sub>t</sub>).</p>
<p><b>Working in order F-I-O.</b> The <b>forget gate</b> (0 = forget, 1 = keep) decides what to remove from the old cell state. The <b>input gate</b> with the candidate decides what new information to write. The cell state is updated by <i>adding</i> these two parts. The <b>output gate</b> decides how much of the cell state is shown as h<sub>t</sub>.</p>
<p><b>Why it works.</b> The cell state changes by addition, so the gradient &part;C<sub>t</sub>/&part;C<sub>t-1</sub> = f<sub>t</sub> can stay close to 1 and does not vanish. Uses: language modelling, translation, speech recognition.</p>""")]
},
"4": {
 "aids": [
  "<b>Under = squeeze, Over = regularise</b>: an <b>under</b>complete autoencoder has a smaller code than the input (the bottleneck does the work); over-complete or large codes need a penalty: sparse (few neurons fire), denoising (noisy input), contractive (small Jacobian).",
  "<b>Denoising makes the decoder's job robust; contractive makes the encoder robust</b>. Denoising: <i>corrupt the input, compare with the clean input</i>.",
  "<b>Sparse AE = KL or L1 penalty on the hidden activations</b>; target average activation &rho; is small (for example 0.05).",
  "<b>Autoencoder is unsupervised</b>: the target is the input itself. Write 'self-supervised / unsupervised' and never 'supervised'.",
  "<b>Hourglass = Encoder, Code, Decoder</b>: x &rarr; h &rarr; x&#770;; loss = reconstruction error L(x, x&#770;) such as mean squared error."],
 "sketch": [
  "<b>Autoencoder (20 s)</b>: draw a wide trapezoid (input x), a narrow rectangle (code h), a wide trapezoid (output x&#770;); write Encoder under the left half and Decoder under the right half.",
  "<b>Sparse AE (15 s)</b>: one wide hidden layer of circles with only 2-3 shaded circles; write 'few neurons active'.",
  "<b>Denoising AE (20 s)</b>: x &rarr; (add noise) &rarr; x&#771; &rarr; encoder &rarr; code &rarr; decoder &rarr; x&#770;; draw a dashed arrow from the clean x to the loss box."],
 "answers": [
  ("What is an autoencoder? Explain the encoder, decoder and bottleneck", "5-8 marks",
   """<p><b>Definition.</b> An autoencoder is an unsupervised neural network trained to <b>copy its input to its output</b> through a narrow internal layer. It learns a compact representation (code) of the data without labels.</p>
<p><b>Architecture (draw the hourglass).</b> (1) The <b>encoder</b> maps the input x to a code h = f(Wx + b), usually with fewer units than the input. (2) The <b>bottleneck</b> (code layer) h is the compressed representation. (3) The <b>decoder</b> reconstructs x&#770; = g(W'h + b') from the code.</p>
<p><b>Training.</b> The loss is the reconstruction error, L(x, x&#770;) = ||x &minus; x&#770;||<sup>2</sup> (mean squared error) for real-valued data or cross-entropy for binary data, minimised by back-propagation. Because the code is smaller than the input, the network cannot copy blindly; it must keep only the most important features.</p>
<p><b>Why the bottleneck.</b> It forces compression, removes noise and redundancy, prevents the network from learning the trivial identity function, and gives useful features.</p>
<p><b>Applications.</b> Dimensionality reduction, denoising, anomaly detection (large reconstruction error = anomaly), feature learning, image compression. <b>Types:</b> undercomplete, sparse, denoising, contractive, variational.</p>"""),
  ("Explain the sparse autoencoder with its loss function", "5-9 marks",
   """<p><b>Definition.</b> A sparse autoencoder adds a <b>sparsity penalty on the hidden activations</b>, so that only a few hidden neurons are active for any input, even when the hidden layer is as large as or larger than the input. Each neuron then specialises in a particular feature.</p>
<p><b>Loss.</b> J<sub>sparse</sub> = L(x, x&#770;) + &beta; &sum;<sub>j</sub> KL(&rho; || &rho;&#770;<sub>j</sub>), where &rho; is the desired average activation (a small value such as 0.05), &rho;&#770;<sub>j</sub> is the actual average activation of hidden neuron j over the training set, &beta; controls the weight of the penalty and KL(&rho; || &rho;&#770;) = &rho; log(&rho;/&rho;&#770;) + (1&minus;&rho;) log((1&minus;&rho;)/(1&minus;&rho;&#770;)). The penalty is zero when &rho;&#770; = &rho; and grows when a neuron is active too often. An alternative is an <b>L1 penalty</b> &lambda; &sum;|h<sub>j</sub>|.</p>
<p><b>Working.</b> Feed input; compute activations; average them over the batch; add the KL term to the reconstruction loss; update weights by back-propagation.</p>
<p><b>Sparse vs undercomplete.</b> Undercomplete limits the <i>size</i> of the code; sparse limits the <i>number of active units</i> (the code can even be wider than the input). <b>Uses:</b> feature learning, pre-training, image patches that resemble edges.</p>""")]
},
"5": {
 "aids": [
  "<b>Transfer learning = F-R-F</b>: <b>F</b>reeze the early layers, <b>R</b>eplace the head, <b>F</b>ine-tune the top layers with a small learning rate.",
  "<b>DenseNet Concatenates, ResNet adds</b>: ResNet y = F(x) + x; DenseNet x<sub>l</sub> = H([x<sub>0</sub>, ..., x<sub>l-1</sub>]). A dense block of L layers has L(L+1)/2 direct connections.",
  "<b>Domain adaptation vs transfer</b>: same task, different data distribution = domain adaptation; a different task is general transfer learning. <b>Homogeneous DA</b> = same feature space; <b>heterogeneous DA</b> = different feature spaces.",
  "<b>Which layers to freeze</b>: early layers are generic (edges, colours) and are reused; late layers are specific and are replaced. Small, similar dataset &rarr; feature extraction only; large dataset &rarr; fine-tune more layers.",
  "<b>Greedy layer-wise pre-training</b> = train one layer at a time without labels (stacked autoencoders / RBMs), then fine-tune the whole network with labels."],
 "sketch": [
  "<b>Transfer learning (30 s)</b>: two rows of boxes. Top row 'source task: ImageNet': Conv1, Conv2, Conv3, FC. Bottom row 'target task': Conv1 (frozen), Conv2 (frozen), Conv3 (fine-tune), NEW head. A thick arrow in the middle labelled 'copy weights'.",
  "<b>Dense block (20 s)</b>: four circles in a row; draw arcs from each circle to every circle on its right; put a 'transition layer (1&times;1 conv + pooling)' box after the block.",
  "<b>Domain adaptation (15 s)</b>: two overlapping blobs (source, target distributions) with an arrow labelled 'align features'."],
 "answers": [
  ("What is transfer learning in a CNN? Explain the general framework", "7-9 marks",
   """<p><b>Definition.</b> Transfer learning reuses a network trained on a large <b>source task</b> (for example ImageNet with 1.2 million images) as the starting point for a related <b>target task</b> that has little data (for example flower or X-ray images). Knowledge learned from the source is <i>transferred</i> to the target.</p>
<p><b>Why it works in a CNN.</b> The early convolutional layers learn <b>generic</b> features (edges, colours, textures) that are useful for almost any image problem; the later layers learn <b>task-specific</b> features.</p>
<p><b>Framework (steps).</b> (1) Choose a pre-trained model (VGG, ResNet, DenseNet). (2) Remove its final classification layer. (3) Add a new head for the target classes. (4) <b>Feature extraction</b>: freeze all convolutional layers and train only the new head. (5) <b>Fine-tuning (optional)</b>: unfreeze the top few blocks and train with a very small learning rate (for example 10<sup>-5</sup>). (6) Evaluate on the target validation data and use data augmentation if data is small.</p>
<p><b>Strategy guide.</b> Small and similar data: feature extraction. Large and similar: fine-tune the top blocks. Small and different: use earlier layers only. Large and different: fine-tune everything.</p>
<p><b>Advantages:</b> less data, faster training, better accuracy. <b>Risk:</b> negative transfer when the domains are too different. Draw the two-row diagram with frozen and fine-tuned blocks.</p>"""),
  ("What is DenseNet? Why do we need it? List its advantages", "5-9 marks",
   """<p><b>Definition.</b> DenseNet (Densely Connected Convolutional Network, Huang et al., 2017) is a CNN in which <b>every layer receives the feature maps of all previous layers and passes its own maps to all later layers</b>. The inputs are <b>concatenated</b>, not added: x<sub>l</sub> = H<sub>l</sub>([x<sub>0</sub>, x<sub>1</sub>, ..., x<sub>l-1</sub>]). A block with L layers has L(L+1)/2 direct connections.</p>
<p><b>Why we need it.</b> In very deep networks the gradient weakens (vanishing gradient), features are re-learned many times, and the number of parameters grows. Dense connections give every layer a short path to the loss and let it reuse earlier features.</p>
<p><b>Architecture.</b> <b>Dense blocks</b> (each layer is BN &rarr; ReLU &rarr; Conv) are separated by <b>transition layers</b> (1&times;1 convolution plus average pooling) that reduce size; a small <b>growth rate k</b> (for example 32) is the number of new maps each layer adds; <b>bottleneck</b> 1&times;1 layers and <b>compression</b> reduce cost. A final global pooling and softmax classify.</p>
<p><b>Advantages.</b> (1) Better gradient flow. (2) Feature reuse. (3) Fewer parameters than a ResNet of similar accuracy. (4) Implicit deep supervision. (5) Less over-fitting on small data. <b>Disadvantage:</b> high memory use because many maps are stored and concatenated.</p>
<p><b>DenseNet vs ResNet.</b> ResNet adds, DenseNet concatenates.</p>""")]
},
"6": {
 "aids": [
  "<b>CNN pipeline = C-R-P-F-S</b>: <b>C</b>onvolution &rarr; <b>R</b>eLU &rarr; <b>P</b>ooling &rarr; <b>F</b>latten / fully connected &rarr; <b>S</b>oftmax.",
  "<b>Recommenders: Content, Collaborative, Hybrid</b> = 'what the item is', 'what similar users liked', 'both together'.",
  "<b>Cold start</b> hurts collaborative filtering (new user or item with no history); <b>over-specialisation</b> (filter bubble) hurts content-based filtering. Say these two words in every pros-and-cons answer.",
  "<b>Four advantages of CNN for images</b>: automatic feature learning, weight sharing (fewer parameters), translation invariance, hierarchy of features.",
  "<b>Applications of deep learning</b>: vision, speech, NLP, recommendation, healthcare, autonomous driving, finance, games."],
 "sketch": [
  "<b>CNN pipeline (20 s)</b>: a small image box, then 'Conv + ReLU', 'Pool', 'Conv + ReLU', 'Pool', 'Flatten + FC', 'Softmax' as boxes in a row with arrows; write 'cat 0.92' at the end.",
  "<b>Recommender types (20 s)</b>: three boxes: 'Content-based: item features', 'Collaborative: user-item matrix', 'Hybrid: combine' with an arrow from the first two into the third."],
 "answers": [
  ("State applications of deep learning. With a diagram explain the use of CNN for image classification", "8-9 marks",
   """<p><b>Applications of deep learning.</b> Computer vision (face recognition, object detection, medical imaging), speech recognition and assistants, natural language processing (translation, chatbots, sentiment analysis), recommender systems, autonomous vehicles, fraud detection, drug discovery, game playing and robotics.</p>
<p><b>CNN for image classification.</b> Image classification assigns one label (for example cat, dog, car) to a whole image. A convolutional neural network does this in stages (draw the pipeline):</p>
<p>(1) <b>Input</b>: pixel array (for example 224&times;224&times;3). (2) <b>Convolution</b>: small filters slide over the image and detect local features such as edges; the same filter weights are shared across the image. (3) <b>ReLU</b> adds non-linearity. (4) <b>Pooling</b> (max pooling) reduces size and gives small shift invariance. (5) Repeat conv-ReLU-pool: early layers detect edges, middle layers shapes and textures, deep layers object parts. (6) <b>Flatten</b> and <b>fully connected</b> layers combine the features. (7) <b>Softmax</b> outputs class probabilities; the largest is the prediction. Training uses labelled images, cross-entropy loss and back-propagation.</p>
<p><b>Advantages of CNN:</b> automatic feature extraction, fewer parameters through weight sharing, translation invariance, and high accuracy. <b>Examples:</b> LeNet, AlexNet, VGG, ResNet, DenseNet. Transfer learning lets us reuse these networks.</p>"""),
  ("Explain content-based, collaborative and hybrid recommender systems with pros and cons", "9 marks",
   """<p><b>Recommender system.</b> It predicts the items (movies, products, songs) a user is likely to like. Three main types:</p>
<p><b>1. Content-based.</b> Recommends items <b>similar to those the user liked before</b>, using item features (genre, keywords, price). A user profile is built from liked items and compared with item profiles by cosine similarity. <i>Pros:</i> needs no other users, handles new items, explains its choices. <i>Cons:</i> over-specialisation (filter bubble), needs good feature data, cannot discover new interests, cold start for new users.</p>
<p><b>2. Collaborative filtering.</b> Recommends items liked by <b>users with similar behaviour</b>, using the user-item rating matrix (user-based, item-based, matrix factorisation). <i>Pros:</i> needs no item features, gives surprising (serendipitous) suggestions, works for any item type. <i>Cons:</i> cold start (new users or items), sparse rating data, scalability, popularity bias.</p>
<p><b>3. Hybrid.</b> Combines both (weighted, switching, mixed, feature combination, or a deep model such as neural collaborative filtering). <i>Pros:</i> overcomes cold start and sparsity, higher accuracy. <i>Cons:</i> more complex and costly to build and tune.</p>
<p>Draw three boxes and a combine arrow, and add a 3-row table (technique, pros, cons) to secure the marks.</p>""")]
}
}
