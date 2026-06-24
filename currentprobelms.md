Hallucinations: If an LLM doesn't know a fact, it will often confidently fabricate an answer because it is statistically imitating the authoritative tone found in its training data
.
"Swiss Cheese" Capabilities: LLMs can solve PhD-level physics but fail simple math (like determining if 9.11 is larger than 9.9) or spelling tasks (like counting the letters in a word). This happens because they don't actually "see" characters, they see numerical tokens, and they have a strictly limited amount of computational power available per token
Hallucinations: The Statistical Imitation of Authority When you ask an LLM a factual question, it does not query an internal database of hard facts; instead, it generates a probabilistic sequence of tokens based on patterns it learned during training
. In its training data, questions like "Who is [Person]?" are almost always followed by confident, authoritative biographies
.
If you ask the model about a completely fabricated person or a topic it doesn't know, it will often try to statistically imitate that same confident format
. The model might internally have a high degree of uncertainty, but it lacks the built-in reflex to say "I don't know" because its training heavily skewed towards providing answers
.
Current Mitigations for Hallucinations:
Refusal Training: Developers now actively probe models to find the boundaries of their knowledge. By asking the model questions based on training documents and seeing where it fails, they can create new training examples where the correct, expected response is "I don't know"
. This teaches the model to associate its internal uncertainty with a refusal to answer
.
Tool Use (Web Search): The knowledge baked into an LLM's parameters is like a vague, lossy memory of the internet
. To prevent it from relying on this vague memory, modern LLMs can emit a special token to pause their text generation and run a web search
. The search results are pasted directly into the model's "context window" (its active working memory), allowing it to cite accurate, real-time sources instead of guessing
.
"Swiss Cheese" Capabilities: Math, Spelling, and the Token Bottleneck LLMs exhibit a "Swiss cheese" profile—capable of answering PhD-level physics questions but failing simple tasks like determining if 9.11 is larger than 9.9 or counting letters
. This happens due to two primary mechanical limitations in how they process information:
1. The "Compute per Token" Limit (Why Math Fails) When an LLM generates text, it processes information from left to right, predicting one token at a time
. For every single token it generates, the network executes a strict, finite amount of computation (a single forward pass through its neural layers)
.
The Limitation: You cannot expect a model to perform complex mental arithmetic in a single token because there simply isn't enough computational depth available in that single forward pass
. If a prompt forces the model to immediately output a final numerical answer, it will guess and often fail
.
Current Mitigations: You must allow the model to distribute its computation across multiple tokens by asking it to think step-by-step and create intermediate calculations
. Even better, you can ask the model to use a Code Interpreter tool. By writing a short Python script to solve the math problem, the LLM outsources the arithmetic to a traditional computer processor, bypassing its own limitations
.
2. Tokenization Blindness (Why Spelling and Counting Fails) LLMs do not perceive the world in individual letters or characters; their entire universe consists of "tokens," which are numeric IDs representing chunks of text
.
The Limitation: When the model looks at a word like "ubiquitous," it does not see 10 individual letters; it might see three opaque token chunks
. Because it cannot "see" the letters inside the token, it fundamentally struggles with tasks like spelling, pulling the third letter from a word, or famously struggling to count how many "R"s are in the word "strawberry"
. This also affects visual counting; if you ask it to count a row of dots, it fails because multiple dots are grouped together into arbitrary token IDs
.
Current Mitigations: Just like with math, the current workaround is to instruct the LLM to use a coding tool
. The task of copy-pasting a word into a Python script is very easy for an LLM
. Once the word is in Python, the code interpreter can easily manipulate and count the characters with perfect accuracy
.