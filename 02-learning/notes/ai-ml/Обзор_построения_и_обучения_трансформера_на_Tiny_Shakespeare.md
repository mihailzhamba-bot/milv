# Обзор построения и обучения трансформера на Tiny Shakespeare

Полная версия. Дата создания: ⁨18.04.2026⁩

---

[0.24 - 0.64] SPEAKER_A
Hi everyone.

[1.44 - 3.52] SPEAKER_A
So by now you have probably heard of ChatGPT.

[3.84 - 6.48] SPEAKER_A
It has taken the world and the AI community by storm.

[6.80 - 12.48] SPEAKER_A
And it is a system that allows you to interact with an AI and give it text based tasks.

[12.64 - 21.04] SPEAKER_A
So, for example, we can ask ChatGPT to write us a small haiku about how important it is that people understand AI, and then they can use it to improve the world and make it more prosperous.

[21.60 - 26.16] SPEAKER_A
So when we run this AI knowledge brings prosperity for all to see.

[26.42 - 27.22] SPEAKER_A
Embrace its power.

[28.10 - 29.14] SPEAKER_A
Okay, not bad.

[29.14 - 35.38] SPEAKER_A
And so you could see that ChatGPT went from left to right and generated all these words sort of sequentially.

[36.02 - 42.02] SPEAKER_A
Now, I asked it already the exact same prompt a little bit earlier and it generated a slightly different outcome.

[42.34 - 43.54] SPEAKER_A
AI is power to grow.

[43.54 - 46.66] SPEAKER_A
Ignorance holds us back, learn, prosperity waits.

[47.46 - 49.86] SPEAKER_A
So, pretty good in both cases and slightly different.

[50.02 - 57.60] SPEAKER_A
So you can see that ChatGPT is a probabilistic system and for any one prompt it can give us multiple answers, sort of replying to it.

[58.40 - 01:00.28] SPEAKER_A
Now, this is just one example of a prompt.

[01:00.28 - 01:02.24] SPEAKER_A
People have come up with many, many examples.

[01:02.40 - 01:09.36] SPEAKER_A
And there are entire websites that index interactions with ChatGPT, and so many of them are quite humorous.

[01:09.44 - 01:11.36] SPEAKER_A
Explain HTML to me like I'm a dog.

[01:12.08 - 01:18.16] SPEAKER_A
Write Release notes for chess 2, write a note about Elon Musk buying a Twitter and so on.

[01:19.29 - 01:23.45] SPEAKER_A
So as an example, please write a breaking news article about a leaf falling from a tree.

[01:24.97 - 01:28.41] SPEAKER_A
In a shocking turn of events, a leaf has fallen from a tree in the local park.

[01:28.57 - 01:34.33] SPEAKER_A
Witnesses report that the leaf, which was previously attached to a branch of a tree, detached itself and fell to the ground.

[01:34.81 - 01:35.69] SPEAKER_A
Very dramatic.

[01:36.01 - 01:38.33] SPEAKER_A
So you can see that this is a pretty remarkable system.

[01:38.57 - 01:47.86] SPEAKER_A
And it is what we call a language model because it models the sequence of words or characters or tokens more generally.

[01:48.10 - 01:51.62] SPEAKER_A
And it knows how sort of words follow each other in English language.

[01:51.94 - 01:56.66] SPEAKER_A
And so from its perspective, what it is doing is it is completing the sequence.

[01:57.06 - 02:01.90] SPEAKER_A
So I give it the start of a sequence and it completes the sequence with the outcome.

[02:01.90 - 02:04.10] SPEAKER_A
And so it's a language model in that sense.

[02:04.74 - 02:11.14] SPEAKER_A
Now I would like to focus on the under the hood components of what makes ChatGPT work.

[02:11.63 - 02:15.71] SPEAKER_A
So what is the neural network under the hood that models the sequence of these words?

[02:16.51 - 02:27.95] SPEAKER_A
And that comes from this paper called Attention Is all youl need in 2017, a landmark paper, a landmark paper in AI that produced and proposed the transformer architecture.

[02:28.75 - 02:34.19] SPEAKER_A
So GPT is short for generatively pre trained transformer.

[02:34.19 - 02:38.19] SPEAKER_A
So transformer is the neural net that actually does all the heavy lifting under the hood.

[02:38.27 - 02:40.52] SPEAKER_A
And it comes from this paper in 2017.

[02:41.16 - 02:45.76] SPEAKER_A
Now if you read this paper, this reads like a pretty random machine translation paper.

[02:45.76 - 02:50.44] SPEAKER_A
And that's because I think the authors didn't fully anticipate the impact that the transformer would have on the field.

[02:51.00 - 03:00.36] SPEAKER_A
And this architecture that they produced in the context of machine translation in their case actually ended up taking over the rest of AI in the next five years after.

[03:00.84 - 03:08.78] SPEAKER_A
And so this architecture, with minor changes, was copy pasted into a huge amount of applications in AI in more recent years.

[03:09.02 - 03:11.90] SPEAKER_A
And that includes at the core of ChatGPT.

[03:12.94 - 03:14.22] SPEAKER_A
Now we are not going to.

[03:14.30 - 03:21.26] SPEAKER_A
What I'd like to do now is I'd like to build out something like ChatGPT, but we're not going to be able to of course reproduce ChatGPT.

[03:21.26 - 03:23.50] SPEAKER_A
This is a very serious production grade system.

[03:23.66 - 03:32.85] SPEAKER_A
It is trained on a good chunk of Internet and then there's a lot of pre training and fine tuning stages to it and so it's very complicated.

[03:33.01 - 03:38.29] SPEAKER_A
What I'd like to focus on is just to train a transformer based language model.

[03:38.45 - 03:42.29] SPEAKER_A
And in our case it's going to be a character level language model.

[03:42.37 - 03:46.21] SPEAKER_A
I still think that is very educational with respect to how these systems work.

[03:46.77 - 03:48.69] SPEAKER_A
So I don't want to train on the chunk of Internet.

[03:48.69 - 03:51.25] SPEAKER_A
We need a smaller data set in this case.

[03:51.25 - 03:54.21] SPEAKER_A
I propose that we work with my favorite toy data set.

[03:54.21 - 03:55.65] SPEAKER_A
It's called Tiny Shakespeare.

[03:56.05 - 04:01.38] SPEAKER_A
And what it is is basically it's a concatenation of all of the works of Shakespeare in my understanding.

[04:01.62 - 04:04.66] SPEAKER_A
And so this is all of Shakespeare in a single file.

[04:05.06 - 04:08.66] SPEAKER_A
This file is about 1 megabyte and it's just all of Shakespeare.

[04:09.62 - 04:14.90] SPEAKER_A
And what we are going to do now is we're going to basically model how these characters follow each other.

[04:15.30 - 04:29.56] SPEAKER_A
So for example, given a chunk of these characters like this, given some context of characters in the past, the transformer neural network will look at the characters that I've highlighted and it's going to predict that G is likely to come next in the sequence.

[04:29.88 - 04:38.52] SPEAKER_A
And it's going to do that because we're going to train that transformer on Shakespeare and it's just going to try to produce character sequences that look like this.

[04:39.32 - 04:42.36] SPEAKER_A
And in that process it's going to model all the patterns inside this data.

[04:43.24 - 04:46.36] SPEAKER_A
So once we've trained the system, I'd just like to give you a preview.

[04:46.92 - 04:49.48] SPEAKER_A
We can generate infinite Shakespeare.

[04:49.48 - 04:53.59] SPEAKER_A
And of course it's a fake thing that looks kind of like Shakespeare.

[04:56.87 - 04:57.83] SPEAKER_A
Apologies for.

[04:57.91 - 05:01.55] SPEAKER_A
There's some jank that I'm not able to Resolve in, in here.

[05:01.55 - 05:09.99] SPEAKER_A
But you can see how this is going character by character, and it's kind of like predicting Shakespeare, like language.

[05:10.23 - 05:18.23] SPEAKER_A
So, verily, my lord, the sights have left the again the king coming with my curses with precious Pale.

[05:18.79 - 05:20.87] SPEAKER_A
And then Tranio says something else, etc.

[05:20.87 - 05:32.71] SPEAKER_A
And this is just coming out of the transformer in a very similar manner as it would come out in ChatGPT, in our case, character by character in ChatGPT, it's coming out on the token by token level.

[05:32.71 - 05:35.75] SPEAKER_A
And tokens are these sort of like little subword pieces.

[05:35.75 - 05:38.63] SPEAKER_A
So they're not word level, they're kind of like word chunk level.

[05:40.63 - 05:51.66] SPEAKER_A
And now I've already written this entire code to train these transformers, and it is in a GitHub repository that you can find, and it's called Nanogpt.

[05:52.70 - 06:00.62] SPEAKER_A
So Nano GPT is a repository that you can find on my GitHub, and it's a repository for training transformers on any given text.

[06:01.18 - 06:06.54] SPEAKER_A
And what I think is interesting about it, because there's many ways to train transformers, but this is a very simple implementation.

[06:06.62 - 06:09.66] SPEAKER_A
So it's just two files of 300 lines of code each.

[06:09.98 - 06:15.84] SPEAKER_A
One file defines the GPT model, that transformer, and one file trains it on some given text data set.

[06:16.40 - 06:25.84] SPEAKER_A
And here I'm showing that if you train it on a open web text data set, which is a fairly large data set of web pages, then I reproduce the performance of GPT2.

[06:26.40 - 06:37.76] SPEAKER_A
So GPT2 is an early version of OpenAI's GPT from 2017, if I recall correctly, and I've only so far reproduced the smallest 124 million parameter model.

[06:38.25 - 06:46.17] SPEAKER_A
But basically this is just proving that the code base is correctly arranged, and I'm able to load the neural network weights that OpenAI has released later.

[06:47.29 - 06:50.49] SPEAKER_A
So you can take a look at the finished code here in nanogpt.

[06:50.65 - 06:56.97] SPEAKER_A
But what I would like to do in this lecture is I would like to basically write this repository from scratch.

[06:57.21 - 07:02.49] SPEAKER_A
So we're going to begin with an empty file and we're going to define a transformer piece by piece.

[07:03.62 - 07:09.86] SPEAKER_A
We're going to train it on the tiny Shakespeare dataset, and we'll see how we can then generate infinite Shakespeare.

[07:10.26 - 07:14.26] SPEAKER_A
And of course this can copy paste to any arbitrary text data set that you like.

[07:14.82 - 07:20.82] SPEAKER_A
But my goal really here is to just make you understand and appreciate how under the hood ChatGPT works.

[07:21.30 - 07:29.86] SPEAKER_A
And really all that's required is a proficiency in Python and some basic understanding of calculus and statistics.

[07:30.39 - 07:34.55] SPEAKER_A
And it would help if you also see my previous videos on the same YouTube channel.

[07:34.63 - 07:42.63] SPEAKER_A
In particular, my make more series where I define smaller and simpler neural network language models.

[07:42.87 - 07:44.95] SPEAKER_A
So multi layered perceptrons and so on.

[07:45.03 - 07:47.51] SPEAKER_A
It really introduces the language modeling framework.

[07:47.67 - 07:51.83] SPEAKER_A
And then here in this video, we're going to focus on the transformer neural network itself.

[07:52.55 - 08:02.42] SPEAKER_A
Okay, so I created a new Google Colab jupyter notebook here, and this will allow me to later easily share this code that we're going to develop together with you, so you can follow along.

[08:02.74 - 08:04.90] SPEAKER_A
So this will be in the video description later.

[08:05.70 - 08:08.26] SPEAKER_A
Now here I've just done some preliminaries.

[08:08.42 - 08:13.94] SPEAKER_A
I downloaded the data set, the tiny Shakespeare data set at this URL and you can see that it's about a 1 megabyte file.

[08:14.66 - 08:18.90] SPEAKER_A
Then here I open the input.txt file and just read in all the text as a string.

[08:19.38 - 08:22.50] SPEAKER_A
And we see that we are working with 1 million characters roughly.

[08:23.52 - 08:27.44] SPEAKER_A
And the first 1,000 characters, if we just print them out, are basically what you would expect.

[08:27.44 - 08:32.64] SPEAKER_A
This is the first 1000 characters of the tiny Shakespeare data set roughly up to here.

[08:33.84 - 08:35.04] SPEAKER_A
So so far so good.

[08:35.28 - 08:40.00] SPEAKER_A
Next we're going to take this text, and the text is a sequence of characters in Python.

[08:40.16 - 08:57.56] SPEAKER_A
So when I call the set constructor on it, I'm just going to get the set of all the characters that occur in this text and then I call list on that to create a list of those characters instead of just a set, so that I have an ordering, an arbitrary ordering, and then I sort that.

[08:58.20 - 09:02.36] SPEAKER_A
So basically we get just all the characters that occur in the entire data set and they're sorted.

[09:02.76 - 09:05.56] SPEAKER_A
Now the number of them is going to be our vocabulary size.

[09:05.56 - 09:08.28] SPEAKER_A
These are the possible elements of our sequences.

[09:08.76 - 09:13.96] SPEAKER_A
And we see that when I print here the characters, there's 65 of them in total.

[09:14.37 - 09:20.93] SPEAKER_A
There's a space character and then all kinds of special characters and then capitals and lowercase letters.

[09:21.17 - 09:27.73] SPEAKER_A
So that's our vocabulary and that's the sort of like possible characters that the model can see or emit.

[09:28.45 - 09:33.49] SPEAKER_A
Okay, so next we would like to develop some strategy to tokenize the input text.

[09:34.21 - 09:44.77] SPEAKER_A
Now when people say tokenize, they mean convert the raw text as a string to some sequence of integers according to some notebook according to some vocabulary of possible elements.

[09:45.67 - 09:49.51] SPEAKER_A
So as an example, here we are going to be building a character level language model.

[09:49.51 - 09:52.95] SPEAKER_A
So we're simply going to be translating individual characters into integers.

[09:53.51 - 09:56.63] SPEAKER_A
So let me show you a chunk of code that sort of does that for us.

[09:57.19 - 10:01.91] SPEAKER_A
So we're building both the encoder and the decoder and let Me just talk through what's happening here.

[10:03.19 - 10:11.27] SPEAKER_A
When we encode an arbitrary text, like hi there, we're going to receive a list of integers that represents that string.

[10:11.69 - 10:14.01] SPEAKER_A
So for example, 46, 47, etc.

[10:14.41 - 10:21.85] SPEAKER_A
And then we also have the reverse mapping, so we can take this list and decode it to get back the exact same string.

[10:22.25 - 10:26.57] SPEAKER_A
So it's really just like a translation to integers and back for arbitrary string.

[10:26.81 - 10:28.97] SPEAKER_A
And for us, it is done on a character level.

[10:30.01 - 10:37.86] SPEAKER_A
Now, the way this was achieved is we just iterate over all the characters here and create a lookup table from the character to the integer and vice versa.

[10:38.02 - 10:47.06] SPEAKER_A
And then to encode some string, we simply translate all the characters individually and to decode it back, we use the reverse mapping and concatenate all of it.

[10:47.54 - 10:53.94] SPEAKER_A
Now, this is only one of many possible encodings or many possible sort of tokenizers, and it's a very simple one.

[10:54.10 - 10:57.30] SPEAKER_A
But there's many other schemas that people have come up with in practice.

[10:57.38 - 10:59.86] SPEAKER_A
So, for example, Google uses a sentence piece.

[11:00.90 - 11:09.08] SPEAKER_A
So sentence piece will also encode text into integers, but in a different schema and using a different vocabulary.

[11:09.40 - 11:13.00] SPEAKER_A
And sentence piece is a subword sort of tokenizer.

[11:13.16 - 11:19.08] SPEAKER_A
And what that means is that you're not encoding entire words, but you're not also encoding individual characters.

[11:19.56 - 11:21.96] SPEAKER_A
It's a subword unit level.

[11:22.20 - 11:24.12] SPEAKER_A
And that's usually what's adopted in practice.

[11:24.28 - 11:32.59] SPEAKER_A
For example, also OpenAI has this library called TicToken that uses a byte pair encoding tokenizer, and that's what GPT uses.

[11:33.23 - 11:38.43] SPEAKER_A
And you can also just encode words into like hello world, into a list of integers.

[11:38.83 - 11:41.55] SPEAKER_A
So as an example, I'm using the TikToken library here.

[11:42.11 - 11:45.71] SPEAKER_A
I'm getting the encoding for GPT2, or that was used for GPT2.

[11:46.27 - 11:52.27] SPEAKER_A
Instead of just having 65 possible characters or tokens, they have 50,000 tokens.

[11:52.83 - 11:55.95] SPEAKER_A
And so when they encode the exact same string, hi there.

[11:56.39 - 12:01.35] SPEAKER_A
We only get a list of three integers, but those integers are not between 0 and 64.

[12:01.51 - 12:06.07] SPEAKER_A
They are between 0 and 50,256.

[12:06.87 - 12:11.75] SPEAKER_A
So basically, you can trade off the codebook size and the sequence lengths.

[12:11.99 - 12:22.87] SPEAKER_A
So you can have very long sequences of integers with very small vocabularies, or you can have short sequences of integers with very large vocabularies.

[12:23.44 - 12:27.68] SPEAKER_A
And so typically people use in practice these subword encodings.

[12:27.76 - 12:30.36] SPEAKER_A
But I'd like to keep our tokenizer very simple.

[12:30.36 - 12:41.44] SPEAKER_A
So we're using character level tokenizer, and that means that we have very small code books, we have very simple encode and decode functions, but we do get very long sequences as a result.

[12:41.84 - 12:45.56] SPEAKER_A
But that's the level at which we're going to stick with this lecture because it's the simplest thing.

[12:45.56 - 12:52.74] SPEAKER_A
Okay, so now that we have an encoder and a decoder, effectively a tokenizer, we can tokenize the entire training set of Shakespeare.

[12:53.22 - 13:00.58] SPEAKER_A
So here's a chunk of code that does that, and I'm going to start to use the Pytorch library and specifically the torch tensor from the Pytorch library.

[13:01.06 - 13:08.90] SPEAKER_A
So we're going to take all of the text in TinyShakespeare, encode it, and then wrap it into a torch tensor to get the data tensor.

[13:09.14 - 13:14.98] SPEAKER_A
So here's what the data tensor looks like when I look at just the first 1000 characters or the 1000 elements of it.

[13:15.78 - 13:24.02] SPEAKER_A
So we see that we have a massive sequence of integers, and this sequence of integers here is basically an identical translation of the first 1,000 characters here.

[13:25.54 - 13:30.02] SPEAKER_A
So I believe, for example, that zero is a newline character and maybe one is a space.

[13:30.50 - 13:35.42] SPEAKER_A
Not 100% sure, but from now on, the entire data set of text is re represented as just.

[13:35.42 - 13:39.46] SPEAKER_A
It's just stretched out as a single very large sequence of integers.

[13:40.26 - 13:42.34] SPEAKER_A
Let me do one more thing before we move on here.

[13:42.67 - 13:46.75] SPEAKER_A
I'd like to separate out our data set into a train and a validation split.

[13:47.23 - 13:54.03] SPEAKER_A
So in particular, we're going to take the first 90% of the data set and consider that to be the training data for the transformer.

[13:54.03 - 13:58.83] SPEAKER_A
And we're going to withhold the last 10% at the end of it to be the validation data.

[13:59.15 - 14:02.43] SPEAKER_A
And this will help us understand to what extent our model is overfitting.

[14:02.59 - 14:10.53] SPEAKER_A
So we're going to basically hide and keep the validation data on the side because we don't want just a perfect memorization of this exact shape Shakespeare.

[14:10.61 - 14:14.45] SPEAKER_A
We want a neural network that sort of creates Shakespeare like text.

[14:14.77 - 14:23.01] SPEAKER_A
And so it should be fairly likely for it to produce the actual, like, stowed away true Shakespeare text.

[14:24.13 - 14:27.33] SPEAKER_A
And so we're going to use this to get a sense of the overfitting.

[14:27.33 - 14:35.17] SPEAKER_A
Okay, so now we would like to start plugging these text sequences or integer sequences into the transformer so that it can train and learn those patterns.

[14:36.14 - 14:41.78] SPEAKER_A
Now, the important thing to realize is we're never going to actually feed entire text into a transformer all at once.

[14:41.78 - 14:44.70] SPEAKER_A
That would be computationally very expensive and prohibitive.

[14:45.18 - 14:57.02] SPEAKER_A
So when we actually train a transformer on a lot of these data sets, we only work with chunks of the data set and when we train the transformer, we basically sample random little chunks out of the training set and train them just chunks at a time.

[14:57.58 - 15:02.95] SPEAKER_A
And these chunks have basically some kind of a length and some maximum length.

[15:03.59 - 15:07.83] SPEAKER_A
Now, the maximum length, typically, at least in the code I usually write, is called block size.

[15:08.95 - 15:13.03] SPEAKER_A
You can find it under different names like context length or something like that.

[15:13.27 - 15:15.03] SPEAKER_A
Let's start with the block size of just 8.

[15:15.27 - 15:17.99] SPEAKER_A
And let me look at the first train data characters.

[15:18.47 - 15:20.67] SPEAKER_A
The first block size plus one characters.

[15:20.67 - 15:22.39] SPEAKER_A
I'll explain why one in a second.

[15:23.67 - 15:28.48] SPEAKER_A
So this is the first nine characters in the sequence in the training set.

[15:29.12 - 15:39.20] SPEAKER_A
Now, what I'd like to point out is that when you sample a chunk of data like this, so say these nine characters out of the training set, this actually has multiple examples packed into it.

[15:40.00 - 15:42.88] SPEAKER_A
And that's because all of these characters follow each other.

[15:43.60 - 15:53.28] SPEAKER_A
And so what this thing is going to say when we plug it into a transformer is we're going to actually simultaneously train it to make prediction at every one of these positions.

[15:54.53 - 16:00.61] SPEAKER_A
Now, in a chunk of nine characters, there's actually eight individual examples packed in there.

[16:01.17 - 16:11.41] SPEAKER_A
So there's the example that when 18 in the context of 18, 47 likely comes next in a context of 18 and 47, 56 comes next.

[16:11.81 - 16:17.09] SPEAKER_A
In the context of 18 47, 56, 57 can come next, and so on.

[16:17.25 - 16:19.33] SPEAKER_A
So that's the eight individual examples.

[16:19.91 - 16:21.51] SPEAKER_A
Let me actually spell it out with code.

[16:22.63 - 16:24.47] SPEAKER_A
So here's a chunk of code to illustrate.

[16:25.11 - 16:27.19] SPEAKER_A
X are the inputs to the transformer.

[16:27.19 - 16:29.51] SPEAKER_A
It will just be the first block size characters.

[16:30.23 - 16:34.19] SPEAKER_A
Y will be the next block size characters.

[16:34.19 - 16:35.51] SPEAKER_A
So it's offset by one.

[16:35.99 - 16:40.71] SPEAKER_A
And that's because Y are the targets for each position in the input.

[16:41.27 - 16:53.40] SPEAKER_A
And then here I'm iterating over all the block size of 8, and the context is always all the characters in X up to T and including T. And the target is always the teeth character.

[16:53.40 - 16:55.60] SPEAKER_A
But in the targets array, Y.

[16:56.08 - 17:00.72] SPEAKER_A
So let me just run this, and basically it spells out what I said in words.

[17:01.28 - 17:09.04] SPEAKER_A
These are the eight examples hidden in a chunk of nine characters that we sampled from the training set.

[17:09.92 - 17:11.36] SPEAKER_A
I want to mention one more thing.

[17:11.76 - 17:18.49] SPEAKER_A
We train on all the horror eight examples here, with context between one all the way up to context of block size.

[17:18.89 - 17:23.73] SPEAKER_A
And we train on that not just for computational reasons, because we happen to have the sequence already or something like that.

[17:23.73 - 17:25.53] SPEAKER_A
It's not just done for efficiency.

[17:25.85 - 17:35.45] SPEAKER_A
It's also done to make the transformer network be used to seeing contexts all the way from as little as one all the way to block size.

[17:35.85 - 17:38.97] SPEAKER_A
And we'd like the transformer to be used to seeing everything in between.

[17:39.55 - 17:47.31] SPEAKER_A
And that's going to be useful later during inference, because while we're sampling, we can start the sampling generation with as little as one character of context.

[17:47.47 - 17:52.27] SPEAKER_A
And the transformer knows how to predict the next character with all the way up to just context of one.

[17:52.59 - 17:55.15] SPEAKER_A
And so then it can predict everything up to block size.

[17:55.31 - 18:03.79] SPEAKER_A
And after block size, we have to start truncating because the transformer will never receive more than block size inputs when it's predicting the next character.

[18:04.76 - 18:09.48] SPEAKER_A
Okay, so we've looked at the time dimension of the tensors that are going to be feeding into the transformer.

[18:09.48 - 18:12.36] SPEAKER_A
There's one more dimension to care about, and that is the batch dimension.

[18:12.76 - 18:24.28] SPEAKER_A
And so as we're sampling these chunks of text, we're going to be actually, every time we're going to feed them into a transformer, we're going to have many batches of multiple chunks of text that are all like stacked up in a single tensor.

[18:24.44 - 18:32.53] SPEAKER_A
And that's just done for efficiency, just so that we can keep the GPUs busy because they are very good at parallel processing of, of data.

[18:33.01 - 18:41.09] SPEAKER_A
And so we just want to process multiple chunks all at the same time, but those chunks are processed completely independently, they don't talk to each other, and so on.

[18:41.49 - 18:44.85] SPEAKER_A
So let me basically just generalize this and introduce a batch dimension.

[18:44.93 - 18:49.73] SPEAKER_A
Here's a chunk of code, let me just run it and then I'm going to explain what it does.

[18:51.81 - 18:56.21] SPEAKER_A
So here, because we're going to start sampling random locations in the data set to pull chunks from.

[18:56.61 - 19:05.53] SPEAKER_A
I am setting the seed so that in the random number generator, so that the numbers I see here are going to be the same numbers you see later if you try to reproduce this.

[19:06.33 - 19:09.93] SPEAKER_A
Now, the batch size here is how many independent sequences we are processing.

[19:10.09 - 19:12.57] SPEAKER_A
Every forward backward pass of the transformer.

[19:13.61 - 19:17.85] SPEAKER_A
The block size, as I explained, is the maximum context length to make those predictions.

[19:18.41 - 19:24.25] SPEAKER_A
So let's say batch size 4, block size 8, and then here's how we get batch for any arbitrary split.

[19:24.81 - 19:27.53] SPEAKER_A
If the split is a training split, then we're going to look at train data.

[19:27.61 - 19:32.25] SPEAKER_A
Otherwise at Validata, that gets us the data array.

[19:32.73 - 19:42.65] SPEAKER_A
And then when I generate random positions to grab a chunk out of, I actually grab, I actually generate batch size, number of random offsets.

[19:43.29 - 19:51.93] SPEAKER_A
So because this is 4, IX is going to be 4 numbers that are randomly generated between 0 and len of data minus block size.

[19:52.42 - 19:54.66] SPEAKER_A
So it's just random offsets into the training set.

[19:55.78 - 20:01.62] SPEAKER_A
And then X's, as I explained, are the first block size characters starting at I.

[20:02.58 - 20:05.94] SPEAKER_A
The y's are the offset by one of that.

[20:06.02 - 20:07.38] SPEAKER_A
So just add plus one.

[20:08.18 - 20:28.99] SPEAKER_A
And then we're going to get those chunks for every one of integers I in ix and use a torch stack to take all those one dimensional tensors, as we saw here, and we're going to stack them up as rows and so they all become a row in a 4 by 8 tensor.

[20:29.63 - 20:48.14] SPEAKER_A
So here's what I'm printing them When I sample a batch XB and yb, the inputs, the transformer now are the input x is the 4 by 8 tensor, four rows of eight columns, and each one of these is a chunk of the training set.

[20:49.58 - 20:58.94] SPEAKER_A
And then the targets here are in the associated array Y, and they will come in to the transformer all the way at the end to create the loss function.

[20:59.42 - 21:03.82] SPEAKER_A
So they will give us the correct answer for every single position inside X.

[21:04.70 - 21:07.58] SPEAKER_A
And then these are the four independent rows.

[21:08.94 - 21:16.68] SPEAKER_A
So spelled out as we did before, this 4 by 8 array contains a total of 32 examples.

[21:17.00 - 21:20.36] SPEAKER_A
And they're completely independent as far as the transformer is concerned.

[21:22.28 - 21:32.04] SPEAKER_A
So when the input is 24, the target is 43, or rather 43 here in the Y array, when the input is 24, 43, the target is 58.

[21:32.92 - 21:36.20] SPEAKER_A
When the input is 24, 43, 58, the target is 5, etc.

[21:36.72 - 21:40.72] SPEAKER_A
Or like when it is a 52, 58 one, the target is 58.

[21:41.76 - 21:44.24] SPEAKER_A
Right, so you can sort of see this spelled out.

[21:44.32 - 21:49.60] SPEAKER_A
These are the 32 independent examples packed in to a single batch of the input X.

[21:50.08 - 21:53.04] SPEAKER_A
And then the desired targets are in Y.

[21:53.84 - 22:11.40] SPEAKER_A
And so now this integer tensor of X is going to feed into the transformer, and that transformer is going to simultaneously process all these examples and then look up the correct integers to predict in every one of these positions in the tensor Y.

[22:11.80 - 22:18.60] SPEAKER_A
Okay, so now that we have our batch of input that we'd like to feed into a transformer, let's start basically feeding this into neural networks.

[22:19.00 - 22:25.24] SPEAKER_A
Now we're going to start off with the simplest possible neural network, which in the case of language modeling, in my opinion, is the Bigram language model.

[22:25.32 - 22:29.32] SPEAKER_A
And we've covered the Bigram language model in my make more series in a lot of depth.

[22:29.93 - 22:31.93] SPEAKER_A
And so here I'm going to sort of go faster.

[22:32.01 - 22:36.97] SPEAKER_A
And let's just implement the Pytorch module directly that implements the Bigram language model.

[22:37.93 - 22:43.21] SPEAKER_A
So I'm importing the PyTorch NN module for reproducibility.

[22:44.09 - 22:48.09] SPEAKER_A
And then here I'm constructing a Bigram language model, which is a subclass of NN module.

[22:49.13 - 22:54.73] SPEAKER_A
And then I'm calling it, and I'm passing in the inputs and the targets, and I'm just printing.

[22:55.38 - 23:05.38] SPEAKER_A
Now, when the inputs and targets come here, you see that I'm just taking the index, the inputs X here, which I renamed to idx, and I'm just passing them into this token embedding table.

[23:06.10 - 23:14.90] SPEAKER_A
So what's going on here is that here in the constructor we are creating a token embedding table and it is of size vocab size by vocab size.

[23:16.34 - 23:23.57] SPEAKER_A
And we're using NN embedding, which is a very thin wrapper around basically a tensor of shape vocab size by vocab size.

[23:24.05 - 23:36.21] SPEAKER_A
And what's happening here is that when we pass IDX here, every single integer in our input is going to refer to this embedding table and is going to pluck out a row of that embedding table corresponding to its index.

[23:36.85 - 23:45.89] SPEAKER_A
So 24 here will go into the embedding table and we'll pluck out the 24th row, and then 43 will go here and pluck out the 43rd row, etc.

[23:46.13 - 23:52.42] SPEAKER_A
And then Pytorch is going to arrange all of this into a batch by time by channel tensor.

[23:52.66 - 24:00.34] SPEAKER_A
In this case, batch is 4, time is 8, and C, which is the channels, is vocab size or 65.

[24:00.74 - 24:12.10] SPEAKER_A
And so we're just going to pluck out all those rows, arrange them in A, B by T by C. And now we're going to interpret this as the logits, which are basically the scores for the next character in a sequence.

[24:12.58 - 24:19.63] SPEAKER_A
And so what's happening here is we are predicting what comes next based on just the individual identity of a single token.

[24:20.03 - 24:27.63] SPEAKER_A
And you can do that because, I mean, currently the tokens are not talking to each other and they're not seeing any context except for they're just seeing themselves.

[24:28.19 - 24:30.51] SPEAKER_A
So I'm a token number five.

[24:30.91 - 24:42.19] SPEAKER_A
And then I can actually make pretty decent predictions about what comes next just by knowing that I'm token five, because some characters follow other characters in typical scenarios.

[24:42.82 - 24:45.86] SPEAKER_A
So we saw a lot of this in a lot more depth in the Make More series.

[24:46.10 - 24:55.22] SPEAKER_A
And here, if I just run this, then we currently get the predictions, the scores, the logits for every one of the four by eight positions.

[24:55.46 - 24:59.38] SPEAKER_A
Now that we've made predictions about what comes next, we'd like to evaluate the loss function.

[24:59.46 - 25:11.07] SPEAKER_A
And so in make more series we saw that a good way to measure a loss or like a quality of the predictions is to use the negative log likelihood loss, which is also implemented in Pytorch under the name Crossentropy.

[25:11.71 - 25:18.43] SPEAKER_A
So what we'd like to do here is loss is the cross entropy on the predictions and the targets.

[25:18.51 - 25:22.35] SPEAKER_A
And so this measures the quality of the logits with respect to the targets.

[25:22.67 - 25:25.55] SPEAKER_A
In other words, we have the identity of the next character.

[25:25.79 - 25:29.71] SPEAKER_A
So how well are we predicting the next character based on the logits?

[25:30.03 - 25:41.17] SPEAKER_A
And intuitively the correct dimension of logits, depending on whatever the target is, should have a very high number and all the other dimensions should be very low number.

[25:41.41 - 25:41.81] SPEAKER_A
Right.

[25:42.61 - 25:44.53] SPEAKER_A
Now the issue is that this won't actually.

[25:44.93 - 25:45.73] SPEAKER_A
This is what we want.

[25:45.73 - 25:48.45] SPEAKER_A
We want to basically output the logits and the loss.

[25:51.01 - 25:55.25] SPEAKER_A
This is what we want, but unfortunately this won't actually run.

[25:55.89 - 25:57.17] SPEAKER_A
We get an error message.

[25:57.17 - 26:00.29] SPEAKER_A
But intuitively we want to measure this.

[26:00.78 - 26:10.62] SPEAKER_A
Now when we go to the Pytorch Crossentropy documentation here, we're trying to call the Crossentropy in its functional form.

[26:10.86 - 26:13.42] SPEAKER_A
So that means we don't have to create like a module for it.

[26:14.22 - 26:20.14] SPEAKER_A
But here when we go to the documentation, you have to look into the details of how Pytorch expects these inputs.

[26:20.22 - 26:33.85] SPEAKER_A
And basically the issue here is Pytorch expects, if you have multidimensional input, which we do because we have A B by T by C tensor, then it actually really wants the channels to be the second dimension here.

[26:34.73 - 26:35.45] SPEAKER_A
So if you.

[26:36.65 - 26:47.69] SPEAKER_A
So basically it wants A B by C by T instead of A B by T by C. And so it's just the details of how Pytorch treats these kinds of inputs.

[26:47.77 - 26:50.73] SPEAKER_A
And so we don't actually want to deal with that.

[26:50.73 - 26:53.93] SPEAKER_A
So what we're going to do instead is we need to basically reshape our logits.

[26:54.56 - 26:55.40] SPEAKER_A
So here's what I like to do.

[26:55.40 - 26:58.16] SPEAKER_A
I like to take basically give names to the dimensions.

[26:58.24 - 27:14.04] SPEAKER_A
So logits shape is B by T X and unpack those numbers and then let's say that logits equals logits view and we want it to be A B times C, B times D by C. So just a two dimensional array, right?

[27:14.04 - 27:26.82] SPEAKER_A
So we're going to take all the, we're going to take all of these positions here and we're going to stretch them out in a one dimensional sequence and preserve the channel dimension as the second dimension.

[27:27.78 - 27:35.62] SPEAKER_A
So we're just kind of like stretching out the array so it's two dimensional and in that case it's going to better conform to what Pytorch sort of expects in its dimensions.

[27:36.26 - 27:47.97] SPEAKER_A
Now we have to do the same to targets, because currently targets are of shape B by T and we want it to be just B times t, so one dimensional.

[27:48.61 - 27:55.09] SPEAKER_A
Now alternatively, you could always still just do minus one because PyTorch will guess what this should be if you want to lay it out.

[27:55.33 - 27:57.49] SPEAKER_A
But let me just be explicit and say butempsd.

[27:58.05 - 28:04.69] SPEAKER_A
Once we've reshaped this, it will match the cross entropy case and then we should be able to evaluate our loss.

[28:06.93 - 28:10.45] SPEAKER_A
Okay, so that ran now and we can do loss.

[28:10.77 - 28:13.65] SPEAKER_A
And so currently we see that the loss is 4.87.

[28:14.85 - 28:21.17] SPEAKER_A
Now, because we have 65 possible vocabulary elements, we can actually guess at what the loss should be.

[28:21.49 - 28:25.65] SPEAKER_A
And in particular we covered negative log likelihood in a lot of detail.

[28:25.89 - 28:33.33] SPEAKER_A
We are expecting log or LN of 165 and negative of that.

[28:33.81 - 28:38.85] SPEAKER_A
So we're expecting the loss to be about 4.17, but we're getting 4.87.

[28:39.09 - 28:42.98] SPEAKER_A
And so that's telling us that the initial predictions are not super diffuse.

[28:42.98 - 28:44.62] SPEAKER_A
They've got a little bit of entropy.

[28:44.62 - 28:45.98] SPEAKER_A
And so we're guessing wrong.

[28:47.26 - 28:52.06] SPEAKER_A
So yes, but actually we are able to evaluate the loss.

[28:52.62 - 28:59.26] SPEAKER_A
Okay, so now that we can evaluate the quality of the model on some data, we'd like to also be able to generate from the model.

[28:59.26 - 29:01.38] SPEAKER_A
So let's do the generation now.

[29:01.38 - 29:05.58] SPEAKER_A
I'm going to go again a little bit faster here because I covered all this already in previous videos.

[29:06.78 - 29:10.23] SPEAKER_A
So here's a generate function for the model.

[29:12.31 - 29:16.79] SPEAKER_A
So we take some, we take the same kind of input IDX here.

[29:17.43 - 29:25.03] SPEAKER_A
And basically this is the current context of some characters in a batch, in some batch.

[29:25.75 - 29:33.43] SPEAKER_A
So it's also B by T. And the job of generate is to basically take this B by T and extend it to be B by T plus 1 plus 2 plus 3.

[29:33.74 - 29:38.78] SPEAKER_A
And so it's just basically it continues the generation in all the batch dimensions in the time dimension.

[29:39.18 - 29:42.46] SPEAKER_A
So that's its job and it will do that for max new tokens.

[29:42.94 - 29:55.90] SPEAKER_A
So you can see here on the bottom there's going to be some stuff here, but on the bottom whatever is predicted is concatenated on top of the previous IDX along the first dimension, which is the time dimension, to create a B by T plus 1.

[29:56.62 - 29:58.14] SPEAKER_A
So that becomes a new IDX.

[29:58.22 - 30:05.74] SPEAKER_A
So the job of generate is to take a B by T and and make it a B T plus 1 plus 2 plus 3 as many as we want, max new tokens.

[30:05.74 - 30:07.66] SPEAKER_A
So this Is the generation from the model.

[30:08.22 - 30:10.54] SPEAKER_A
Now inside the generation, what are we doing?

[30:10.78 - 30:13.98] SPEAKER_A
We're taking the current indices, we're getting the predictions.

[30:14.62 - 30:17.18] SPEAKER_A
So we get those are in the logits.

[30:17.98 - 30:22.18] SPEAKER_A
And then the loss here is going to be ignored because we're not using that.

[30:22.18 - 30:27.24] SPEAKER_A
And we have no targets that are sort of ground truth targets that we're going to be comparing with.

[30:28.52 - 30:32.12] SPEAKER_A
Then once we get the logits we are only focusing on the last step.

[30:32.76 - 30:42.04] SPEAKER_A
So instead of a B by T by C we're going to pluck out the negative one, the last element in the time dimension, because those are the predictions for what comes next.

[30:42.68 - 30:47.08] SPEAKER_A
So that gives us the logits which we then convert to probabilities via softmax.

[30:47.40 - 30:53.38] SPEAKER_A
And then we use Torch multinomial to sample from those probabilities and we ask Pytorch to give us one sample.

[30:53.78 - 31:02.34] SPEAKER_A
And so IDX next will become a B1 because in each one of the batch dimensions we're going to have a single prediction for what comes next.

[31:02.42 - 31:05.94] SPEAKER_A
So this numsamples equals one will make this be a one.

[31:07.22 - 31:18.66] SPEAKER_A
And then we're going to take those integers that come from the sampling process according to the probability distribution given here and those integers get just concatenated on top of the current sort of like running stream of integers.

[31:19.24 - 31:22.84] SPEAKER_A
And this gives us a P by T +1 and then we can return that.

[31:23.48 - 31:30.68] SPEAKER_A
Now one thing here is you see how I'm calling self of idx which will end up going to the forward function.

[31:31.00 - 31:32.52] SPEAKER_A
I'm not providing any targets.

[31:32.84 - 31:37.72] SPEAKER_A
So currently this would give an error because targets is sort of like not given.

[31:38.28 - 31:39.80] SPEAKER_A
So targets has to be optional.

[31:39.96 - 31:41.88] SPEAKER_A
So targets is none by default.

[31:42.12 - 31:46.85] SPEAKER_A
And then if targets is none, then there's no loss to create.

[31:46.85 - 31:51.89] SPEAKER_A
So it's just loss is none, but else all of this happens and we can create a loss.

[31:53.01 - 31:57.61] SPEAKER_A
So this will make it so if we have the targets, we provide them and get a loss.

[31:57.61 - 32:00.45] SPEAKER_A
If we have no targets it will just get the logits.

[32:01.57 - 32:07.49] SPEAKER_A
So this here will generate from the model and let's take that for a ride now.

[32:09.33 - 32:09.89] SPEAKER_A
Oops.

[32:10.89 - 32:18.65] SPEAKER_A
So I have another code chunk here which will generate for the model from the model and okay, this is kind of crazy, so maybe let me, let me break this down.

[32:19.37 - 32:21.21] SPEAKER_A
So these are the IDX right?

[32:24.81 - 32:28.89] SPEAKER_A
I'm creating a batch will be just one, time will be just one.

[32:29.69 - 32:36.65] SPEAKER_A
So I'm creating a little one by one tensor and it's holding a zero and the D type, the data type is integer.

[32:37.42 - 32:39.74] SPEAKER_A
So 0 is going to be how we kick off the Generation.

[32:40.06 - 32:45.66] SPEAKER_A
And remember that zero is the element standing for a new line character.

[32:45.66 - 32:51.34] SPEAKER_A
So it's kind of like a reasonable thing to feed in as the very first character in a sequence to be the new line.

[32:52.94 - 32:56.06] SPEAKER_A
So it's going to be idx, which we're going to feed in here.

[32:56.06 - 33:01.10] SPEAKER_A
Then we're going to ask for 100 tokens and then end generate will continue that.

[33:01.82 - 33:14.48] SPEAKER_A
Now because generate works on the level of batches, we then have to index into the zeroth row to basically unplug the single batch dimension that exists.

[33:14.96 - 33:33.54] SPEAKER_A
And then that gives us a time steps, just a one dimensional array of all the indices which we will convert to simple Python list from Pytorch Tensor so that that can feed into our decode function and convert those integers into text.

[33:34.02 - 33:37.70] SPEAKER_A
So let me bring this back and we're generating 100 tokens, let's run.

[33:38.82 - 33:41.38] SPEAKER_A
And here's the generation that we achieved.

[33:41.94 - 33:43.34] SPEAKER_A
So obviously it's garbage.

[33:43.34 - 33:46.26] SPEAKER_A
And the reason it's garbage is because this is a totally random model.

[33:46.50 - 33:48.74] SPEAKER_A
So next up we're going to want to train this model.

[33:49.14 - 34:05.95] SPEAKER_A
Now one more thing I wanted to point out here is this function is written to be general, but it's kind of like ridiculous right now because we're feeding in all this, we're building out this context and we're concatenating it all and we're always feeding it all into the model.

[34:06.75 - 34:09.99] SPEAKER_A
But that's kind of ridiculous because this is just a simple bigram model.

[34:09.99 - 34:26.85] SPEAKER_A
So to make for example, this prediction about K, we only needed this W. But actually what we fed into the model is we fed the entire sequence and then we only looked at the very last piece and predicted K. So the only reason I'm writing it in this way is because right now this is a bigram model.

[34:26.93 - 34:36.61] SPEAKER_A
But I'd like to keep this function fixed and I'd like it to work later when our characters actually basically look further in the history.

[34:37.01 - 34:38.77] SPEAKER_A
And so right now the history is not used.

[34:38.85 - 34:42.85] SPEAKER_A
So this looks silly, but eventually the history will be used.

[34:43.09 - 34:45.41] SPEAKER_A
And so that's why we want to do it this way.

[34:45.65 - 34:47.01] SPEAKER_A
So just a quick comment on that.

[34:47.65 - 34:53.25] SPEAKER_A
So now we see that this is random, so let's train the model so it becomes a bit less random.

[34:53.33 - 34:54.85] SPEAKER_A
Okay, let's now train the model.

[34:55.17 - 34:59.09] SPEAKER_A
So first what I'm going to do is I'm going to create a Pytorch optimization object.

[34:59.81 - 35:11.09] SPEAKER_A
So here we are using the optimizer Adam W. Now, in the Make More series, we've only ever used stochastic gradient descent the simplest possible optimizer which you can get using the SGD instead.

[35:11.41 - 35:16.29] SPEAKER_A
But I want to use adam, which is a much more advanced and popular optimizer and it works extremely well.

[35:16.61 - 35:21.33] SPEAKER_A
For typical good setting for the Learning rate is roughly 3e, negative 4.

[35:22.01 - 35:26.77] SPEAKER_A
But for very, very small networks, like is the case here, you can get away with much, much higher learning rates.

[35:26.77 - 35:29.05] SPEAKER_A
Wanting negative 3 or even higher probably.

[35:29.69 - 35:36.65] SPEAKER_A
But let me create the optimizer object which will basically take the gradients and update the parameters using the gradients.

[35:37.69 - 35:41.37] SPEAKER_A
And then here our batch size up above was only 4.

[35:41.37 - 35:43.85] SPEAKER_A
So let me actually use something bigger, let's say 32.

[35:44.09 - 35:58.69] SPEAKER_A
And then for some number of steps we are sampling a new batch of data, we're evaluating the loss, we're zeroing out all the gradients from the previous step, getting the gradients for all the parameters and then using those gradients to update our parameters.

[35:58.69 - 36:01.77] SPEAKER_A
So typical training loop as we saw in the make more series.

[36:02.65 - 36:08.65] SPEAKER_A
So let me now run this for say 100 iterations and let's see what kind of losses we're going to get.

[36:10.73 - 36:17.21] SPEAKER_A
So we started around 4.7 and now we're getting down to like 4.6, 4.5, etc.

[36:17.21 - 36:19.42] SPEAKER_A
So the optimization is definitely happening.

[36:19.66 - 36:28.62] SPEAKER_A
But let's sort of try to increase number of iterations and only print at the end because we probably want to train for longer.

[36:30.30 - 36:31.94] SPEAKER_A
Okay, so we're down to 3.6.

[36:31.94 - 36:36.70] SPEAKER_A
Roughly, roughly down to 3.

[36:41.50 - 36:43.10] SPEAKER_A
This is the most janky optimization.

[36:47.35 - 36:47.95] SPEAKER_A
Okay, it's working.

[36:47.95 - 36:49.11] SPEAKER_A
Let's just do 10,000.

[36:51.43 - 36:57.83] SPEAKER_A
And then from here we want to copy this and hopefully we're going to get something reasonable.

[36:57.83 - 37:06.71] SPEAKER_A
And of course it's not going to be Shakespeare from a bigram model, but at least we see that the loss is improving and hopefully we're expecting something a bit more reasonable.

[37:07.67 - 37:09.83] SPEAKER_A
Okay, so we're down at about 2.5 ish.

[37:10.21 - 37:11.01] SPEAKER_A
Let's see what we get.

[37:11.49 - 37:15.09] SPEAKER_A
Okay, dramatic improvement certainly on what we had here.

[37:15.97 - 37:18.53] SPEAKER_A
So let me just increase the number of tokens.

[37:19.01 - 37:30.53] SPEAKER_A
Okay, so we see that we're starting to get something at least like reasonable ish, certainly not Shakespeare, but the model is making progress.

[37:30.77 - 37:32.93] SPEAKER_A
So that is the simplest possible model.

[37:34.21 - 37:41.52] SPEAKER_A
So now what I'd like to do is obviously this is a very simple model because the tokens are not talking to each other.

[37:41.76 - 37:48.40] SPEAKER_A
So given the previous context of whatever was generated, we're only looking at the very last character to make the predictions about what comes next.

[37:48.80 - 37:57.28] SPEAKER_A
So now these, now these tokens have to start talking to each other and figuring out what is in the context so that they can make better predictions for what comes next.

[37:57.36 - 38:00.24] SPEAKER_A
And this is how we're going to kick off the transformer.

[38:00.40 - 38:05.15] SPEAKER_A
Okay, so next I took the code that we developed in this jupyter notebook and I converted it to be a script.

[38:05.55 - 38:11.95] SPEAKER_A
And I'm doing this because I just want to simplify our intermediate work into just the final product that we have at this point.

[38:13.31 - 38:16.67] SPEAKER_A
So in the top here, I put all the hyperparameters that we've defined.

[38:16.67 - 38:19.71] SPEAKER_A
I introduced a few, and I'm going to speak to that in a little bit.

[38:20.11 - 38:35.01] SPEAKER_A
Otherwise a lot of this should be recognizable reproducibility, read data, get the encoder and the decoder created, create the train and test splits, use the kind of like data loader that gets a batch of the inputs and targets.

[38:35.81 - 38:37.97] SPEAKER_A
This is new and I'll talk about it in a second.

[38:38.93 - 38:45.09] SPEAKER_A
Now this is the background language model that we developed and it can forward and give us a logits and loss and it can generate.

[38:46.69 - 38:50.13] SPEAKER_A
And then here we are creating the optimizer and this is the training loop.

[38:52.13 - 38:54.13] SPEAKER_A
So everything here should look pretty familiar.

[38:54.43 - 39:00.43] SPEAKER_A
Now, some of the small things that I added, number one, I added the ability to run on a GPU if you have it.

[39:00.75 - 39:06.59] SPEAKER_A
So if you have a gpu, then this will use CUDA instead of just CPU and everything will be a lot more faster.

[39:07.23 - 39:12.99] SPEAKER_A
Now, when device becomes cuda, then we need to make sure that when we load the data, we move it to device.

[39:14.03 - 39:18.51] SPEAKER_A
When we create the model, we want to move the model parameters to device.

[39:19.15 - 39:33.18] SPEAKER_A
So as an example, here we have the NN embedding table and it's got a dot weight inside it, which stores the sort of lookup table so that would be moved to the GPU so that all the calculations here happen on the GPU and they can be a lot faster.

[39:33.90 - 39:39.58] SPEAKER_A
And then finally here when I'm creating the context that feeds into generate, I have to make sure that I create on the device.

[39:40.46 - 39:52.99] SPEAKER_A
Number two, what I introduced is the fact that here in the training loop here I was just printing the loss dot item inside the training loop.

[39:52.99 - 39:57.99] SPEAKER_A
But this is a very noisy measurement of the current loss because every batch will be more or less lucky.

[39:58.55 - 40:03.83] SPEAKER_A
And so what I want to do usually is I have an estimate loss function.

[40:04.23 - 40:13.03] SPEAKER_A
And the estimate loss basically then goes up here and it averages up the loss over multiple batches.

[40:13.97 - 40:22.13] SPEAKER_A
So in particular we're going to iterate eval itertimes and we're going to basically get our loss and then we're going to get the average loss for both splits.

[40:22.45 - 40:24.29] SPEAKER_A
And so this will be a lot less noisy.

[40:25.09 - 40:30.69] SPEAKER_A
So here when we call the estimate loss, we're going to report the pretty accurate train and validation loss.

[40:31.97 - 40:34.29] SPEAKER_A
Now, when we come back up, you'll notice a few things.

[40:34.29 - 40:40.34] SPEAKER_A
Here I'm setting the model to evaluation phase and down here I'm resetting it back to train training phase.

[40:40.82 - 40:48.10] SPEAKER_A
Now, right now for our model as is, this doesn't actually do anything because the only thing inside this model is this NN embedding.

[40:48.58 - 40:56.26] SPEAKER_A
And this network would behave both would behave the same in both evaluation mode and training mode.

[40:56.34 - 40:59.38] SPEAKER_A
We have no dropout layers, we have no batch norm layers, etc.

[40:59.54 - 41:08.66] SPEAKER_A
But it is a good practice to think through what mode your neural network is in because some layers will have different behavior at inference time or training time.

[41:09.62 - 41:13.70] SPEAKER_A
And there's also this context manager, Torch Nograd.

[41:13.70 - 41:19.46] SPEAKER_A
And this is just telling Pytorch that everything that happens inside this function we will not call backward on.

[41:19.94 - 41:28.18] SPEAKER_A
And so Pytorch can be a lot more efficient with its memory use because it doesn't have to store all the intermediate variables because we're never going to call backward.

[41:28.58 - 41:31.54] SPEAKER_A
And so it can be a lot more memory efficient in that way.

[41:31.92 - 41:36.64] SPEAKER_A
So also a good practice to tell Pytorch when we don't intend to do backpropagation.

[41:37.84 - 41:42.24] SPEAKER_A
So right now this script is about 120 lines of code.

[41:42.72 - 41:44.56] SPEAKER_A
And that's kind of our starter code.

[41:45.20 - 41:48.32] SPEAKER_A
I'm calling it Bigram PY and I'm going to release it later.

[41:48.80 - 41:53.84] SPEAKER_A
Now running this script gives us output in the terminal and it looks something like this.

[41:54.64 - 41:59.44] SPEAKER_A
It basically as I ran this code, it was giving me the train loss and VAL loss.

[41:59.75 - 42:04.15] SPEAKER_A
And we see that we convert to somewhere around 2.5 with the Bigram model.

[42:04.31 - 42:07.03] SPEAKER_A
And then here's the sample that we produced at the end.

[42:08.31 - 42:13.11] SPEAKER_A
And so we have everything packaged up in the script and we're in a good position now to iterate on this.

[42:13.35 - 42:20.47] SPEAKER_A
Okay, so we are almost ready to start writing our very first self attention block for processing these tokens.

[42:21.27 - 42:28.89] SPEAKER_A
Now, before we actually get there, I want to get you used to a mathematical trick that is used in the self attention inside a transformer.

[42:28.89 - 42:34.05] SPEAKER_A
And it's really just like at the heart of an efficient implementation of self attention.

[42:34.53 - 42:44.13] SPEAKER_A
And so I want to work with this toy example to just get used to this operation and then it's going to make it much more clear once we actually get to it in the script again.

[42:45.49 - 42:50.61] SPEAKER_A
So let's create A, B, C Where B, T and C are just 4, 8 and 2 in this toy example.

[42:51.09 - 42:52.69] SPEAKER_A
And these are basically channels.

[42:52.93 - 42:59.69] SPEAKER_A
And we have batches and we have the time component, and we have some information at each point in the sequence.

[42:59.93 - 43:05.53] SPEAKER_A
So C. Now what we would like to do is we would like these tokens.

[43:05.69 - 43:08.25] SPEAKER_A
So we have up to eight tokens here in a batch.

[43:08.49 - 43:11.17] SPEAKER_A
And these eight tokens are currently not talking to each other.

[43:11.17 - 43:12.65] SPEAKER_A
And we would like them to talk to each other.

[43:12.65 - 43:13.77] SPEAKER_A
We'd like to couple them.

[43:14.81 - 43:19.53] SPEAKER_A
And in particular we want to couple them in a very specific way.

[43:20.09 - 43:30.40] SPEAKER_A
So the token, for example, at the fifth location, it should not communicate with tokens in the sixth, seventh and eighth location because those are future tokens in the sequence.

[43:30.88 - 43:35.44] SPEAKER_A
The token on the fifth location should only talk to the one in the fourth, third, second and first.

[43:36.96 - 43:40.80] SPEAKER_A
So information only flows from previous context to the current time step.

[43:41.20 - 43:45.20] SPEAKER_A
And we cannot get any information from the future because we are about to try to predict the future.

[43:46.72 - 43:50.48] SPEAKER_A
So what is the easiest way for tokens to communicate?

[43:50.96 - 43:51.40] SPEAKER_A
Okay.

[43:51.40 - 43:54.56] SPEAKER_A
The easiest way I would say is, okay, if we are up to.

[43:54.56 - 44:03.84] SPEAKER_A
If we're a fifth token and I'd like to communicate with my past, the simplest way we can do that is to just do a weight, is to just do an average of all the.

[44:04.32 - 44:05.76] SPEAKER_A
Of all the preceding elements.

[44:06.00 - 44:25.01] SPEAKER_A
So, for example, if I'm the fifth token, I would like to take the channels that make up that are information at my step, but then also the channels from the fourth step, third step, second step, and the first step, I'd like to average those up and then that would become sort of like a feature vector that summarizes me in the context of my history.

[44:25.81 - 44:30.41] SPEAKER_A
Now, of course, just doing a sum or like an average is an extremely weak form of interaction.

[44:30.41 - 44:32.81] SPEAKER_A
Like this communication is extremely lossy.

[44:32.81 - 44:36.45] SPEAKER_A
We've lost a ton of information about the spatial arrangements of all those tokens.

[44:37.01 - 44:38.13] SPEAKER_A
But that's okay for now.

[44:38.13 - 44:40.29] SPEAKER_A
We'll see how we can bring that information back later.

[44:40.93 - 44:56.70] SPEAKER_A
For now, what we would like to do is for every single batch element independently, for every teeth token in that sequence, we'd like to now calculate the average of all the vectors in all the previous tokens and also at this token.

[44:57.42 - 44:58.54] SPEAKER_A
So let's write that out.

[44:59.82 - 45:05.26] SPEAKER_A
I have a small snippet here, and instead of just fumbling around, let me just copy paste it and talk to it.

[45:06.54 - 45:18.97] SPEAKER_A
So in other words, we're going to create X and bow is short for bag of words, because bag of words is kind of like a term that people use when you are Just averaging up things.

[45:18.97 - 45:20.29] SPEAKER_A
So this is just a bag of words.

[45:20.53 - 45:25.37] SPEAKER_A
Basically there's a word stored on every one of these eight locations and we're doing a bag of words.

[45:25.37 - 45:26.37] SPEAKER_A
So just averaging.

[45:27.49 - 45:31.97] SPEAKER_A
So in the beginning we're going to say that it's just initialized at zero and then I'm doing a for loop here.

[45:31.97 - 45:33.17] SPEAKER_A
So we're not being efficient yet.

[45:33.25 - 45:33.89] SPEAKER_A
That's coming.

[45:34.37 - 45:39.30] SPEAKER_A
But for now we're just iterating over all the batch dimensions independently, iterating over time.

[45:40.10 - 45:49.46] SPEAKER_A
And then the previous tokens are at this batch dimension and then everything up to and including the teeth token.

[45:49.70 - 45:59.30] SPEAKER_A
Okay, so when we slice out X in this way XPREV becomes of shape how many teeth elements there were in the past.

[45:59.62 - 46:11.27] SPEAKER_A
And then of course C. So all the two dimensional information from these little tokens, so that's the previous sort of chunk of tokens from my current sequence.

[46:11.75 - 46:15.67] SPEAKER_A
And then I'm just doing the average or the mean over the 0th dimension.

[46:15.67 - 46:24.47] SPEAKER_A
So I'm averaging out the time here and I'm just going to get a little C1 dimensional vector which I'm going to store in X bag of words.

[46:25.19 - 46:26.23] SPEAKER_A
So I can run this.

[46:26.79 - 46:32.65] SPEAKER_A
And this is not going to be very informative because so this is x of 0.

[46:32.65 - 46:36.57] SPEAKER_A
So this is the 0th batch element and then Expo at 0.

[46:37.21 - 46:47.05] SPEAKER_A
Now you see how the at the first location here you see that the two are equal and that's because we're just doing an average of this one token.

[46:47.61 - 46:56.66] SPEAKER_A
But here, this one is now an average of these two and now this one is an average of these three and so on.

[46:58.66 - 47:02.42] SPEAKER_A
And this last one is the average of all of these elements.

[47:02.42 - 47:07.14] SPEAKER_A
So vertical average just averaging up all the tokens now gives this outcome here.

[47:08.50 - 47:11.54] SPEAKER_A
So this is all well and good, but this is very inefficient.

[47:11.94 - 47:16.66] SPEAKER_A
Now the trick is that we can be very, very efficient about doing this using matrix multiplication.

[47:17.46 - 47:18.98] SPEAKER_A
So that's the mathematical trick.

[47:18.98 - 47:20.18] SPEAKER_A
And let me show you what I mean.

[47:20.50 - 47:22.18] SPEAKER_A
Let's work with the toy example here.

[47:23.06 - 47:24.34] SPEAKER_A
Let me run it and I'll explain.

[47:25.30 - 47:38.66] SPEAKER_A
I have a simple matrix here that is three by three of all ones, A matrix B of just random numbers and it's a three by two and a matrix C which will be three by three, multiply three by two which will give out a three by two.

[47:39.38 - 47:42.90] SPEAKER_A
So here we're just using matrix multiplication.

[47:43.38 - 47:51.83] SPEAKER_A
So A multiply B gives us C. Okay, so how are these numbers in C achieved?

[47:51.83 - 47:52.19] SPEAKER_A
Right.

[47:52.27 - 47:59.47] SPEAKER_A
So this number in the top left is the first row of a dot product with the first column of B.

[48:00.03 - 48:10.03] SPEAKER_A
And since all the, the row of A right now is all just ones, then the dot product here with, with this column of B is just going to do a sum of these of this column.

[48:10.11 - 48:12.43] SPEAKER_A
So two plus six plus six is 14.

[48:13.64 - 48:17.12] SPEAKER_A
The element here in the output of C is also the first column here.

[48:17.12 - 48:21.16] SPEAKER_A
The first row of A multiplied now with the second column of B.

[48:21.56 - 48:23.88] SPEAKER_A
So 7 plus 45 is 16.

[48:24.84 - 48:26.44] SPEAKER_A
Now you see that there's repeating elements here.

[48:26.44 - 48:31.56] SPEAKER_A
So this 14 again is because this row is again all ones, and it's multiplying the first column of B.

[48:31.56 - 48:32.36] SPEAKER_A
So we get 14.

[48:33.08 - 48:33.96] SPEAKER_A
And this one is.

[48:34.36 - 48:35.00] SPEAKER_A
And so on.

[48:35.00 - 48:39.44] SPEAKER_A
So this last number here is the last row, dot product, last column.

[48:40.32 - 48:42.48] SPEAKER_A
Now, the trick here is the following.

[48:43.28 - 48:45.04] SPEAKER_A
This is just a boring number of.

[48:46.32 - 48:48.72] SPEAKER_A
It's just a boring array of all ones.

[48:48.96 - 48:56.16] SPEAKER_A
But torch has this function called trill, which is short for a triangular, something like that.

[48:56.48 - 49:01.76] SPEAKER_A
And you can wrap it in torch at once and it will just return the lower triangular portion of this.

[49:02.48 - 49:07.41] SPEAKER_A
Okay, so now it will basically zero out these guys here.

[49:07.41 - 49:09.33] SPEAKER_A
So we just get the lower triangular part.

[49:09.65 - 49:11.89] SPEAKER_A
Well, what happens if we do that?

[49:15.09 - 49:18.05] SPEAKER_A
So now we'll have A like this, and B like this.

[49:18.05 - 49:19.65] SPEAKER_A
And now what are we getting here in C?

[49:20.29 - 49:21.49] SPEAKER_A
Well, what is this number?

[49:21.81 - 49:25.09] SPEAKER_A
Well, this is the first row times the first column.

[49:25.33 - 49:30.65] SPEAKER_A
And because this is zeros, these elements here are now ignored.

[49:30.65 - 49:36.30] SPEAKER_A
So we just get a two, and then this number here is the first row times the second column.

[49:36.54 - 49:38.38] SPEAKER_A
And because these are zeros, they get ignored.

[49:38.38 - 49:39.66] SPEAKER_A
And it's just seven.

[49:40.06 - 49:41.58] SPEAKER_A
The seven multiplies this one.

[49:42.30 - 49:45.26] SPEAKER_A
But look what happened here, because this is one and then zeros.

[49:46.14 - 49:50.94] SPEAKER_A
What ended up happening is we're just plucking out this row of B and that's what we got.

[49:52.22 - 49:54.78] SPEAKER_A
Now here we have 1, 1, 0.

[49:55.34 - 50:02.59] SPEAKER_A
So here 1, 1, 0 dot product with these two columns will now give us 2 plus 6, which is 8, and 7 plus 4, which is 11.

[50:03.23 - 50:07.95] SPEAKER_A
And because this is 111, we ended up with the addition of all of them.

[50:08.67 - 50:24.11] SPEAKER_A
And so basically, depending on how many ones and zeros we have here, we are basically doing a sum currently of a variable number of these rows, and that gets deposited into C. So currently we're doing sums because these are ones.

[50:24.19 - 50:26.19] SPEAKER_A
But we can also do average, right?

[50:26.60 - 50:34.88] SPEAKER_A
And you can start to see how we could do average of the rows of B sort of in incremental fashion, because we don't have to.

[50:34.88 - 50:38.48] SPEAKER_A
We can basically normalize these rows so that they sum to one.

[50:38.48 - 50:39.80] SPEAKER_A
And then we're going to get an average.

[50:40.28 - 50:55.97] SPEAKER_A
So if we took A and then we did A equals a divide torch sum of A in the oneth dimension and then let's keep dim as true.

[50:56.45 - 50:58.29] SPEAKER_A
So therefore the broadcasting will work out.

[50:58.77 - 51:03.49] SPEAKER_A
So if I rerun this, you see now that these rows now sum to 1.

[51:03.81 - 51:06.61] SPEAKER_A
So this row is 1, this row is 0.5, 0.50.

[51:06.77 - 51:08.45] SPEAKER_A
And here we get one thirds.

[51:08.85 - 51:12.69] SPEAKER_A
And now when we do A multiply B, what are we getting here?

[51:12.69 - 51:16.05] SPEAKER_A
We are just getting the first row, first row here.

[51:16.05 - 51:19.17] SPEAKER_A
Now we are getting the average of the first two rows.

[51:20.93 - 51:25.17] SPEAKER_A
Okay, so 2 and 6 average is 4, and 4 and 7 average is 5.5.

[51:25.97 - 51:30.85] SPEAKER_A
And on the bottom here we are now getting the average of these three rows.

[51:31.49 - 51:35.57] SPEAKER_A
So the average of all of elements of B are now deposited here.

[51:36.37 - 51:54.20] SPEAKER_A
And so you can see that by manipulating these elements of this multiplying matrix and then multiplying it with any given matrix, we can do these averages in this incremental fashion because we just get and we can manipulate that based on the elements of A.

[51:54.52 - 51:55.96] SPEAKER_A
Okay, so that's very convenient.

[51:56.20 - 52:01.64] SPEAKER_A
So let's swing back up here and see how we can vectorize this and make it much more efficient using what we've learned.

[52:02.28 - 52:06.60] SPEAKER_A
So in particular we are going to produce an array A.

[52:06.84 - 52:09.40] SPEAKER_A
But here I'm going to call it weigh, short for weights.

[52:10.23 - 52:10.95] SPEAKER_A
But this is ra.

[52:12.63 - 52:16.31] SPEAKER_A
And this is how much of every row we want to average up.

[52:16.55 - 52:19.67] SPEAKER_A
And it's going to be an average because you can see that these rows sum to one.

[52:21.03 - 52:21.83] SPEAKER_A
So this is ra.

[52:22.31 - 52:26.55] SPEAKER_A
And then our B in this example of course is X.

[52:27.75 - 52:38.25] SPEAKER_A
So what's going to happen here now is that we are going to have an Expo 2 and this Expo 2 is going to be way multiplying RX.

[52:39.37 - 52:40.49] SPEAKER_A
So let's think this through.

[52:40.65 - 52:51.29] SPEAKER_A
Wei is T by T. And this is matrix multiplying in Pytorch A, B by T by C. And it's giving us what shape.

[52:51.77 - 52:55.13] SPEAKER_A
So Pytorch will come here and it will see that these shapes are not the same.

[52:55.69 - 52:57.69] SPEAKER_A
So it will create a batch dimension here.

[52:58.09 - 53:00.09] SPEAKER_A
And this is a batched matrix multiply.

[53:01.14 - 53:07.46] SPEAKER_A
And so it will apply this matrix multiplication in all the batch elements in parallel and individually.

[53:07.94 - 53:14.26] SPEAKER_A
And then for each batch element there will be a T by T multiplying T by C exactly as we had below.

[53:16.82 - 53:25.54] SPEAKER_A
So this will now create B by T by C and Xbow 2 will now become identical to Xbow.

[53:26.91 - 53:35.79] SPEAKER_A
So we can see that torch allclose of Xbow and Expo 2 should be true now.

[53:37.39 - 53:42.03] SPEAKER_A
So this kind of like convinces us that these are in fact the same.

[53:42.91 - 53:46.03] SPEAKER_A
So Xbow and Xbow 2, if I just print them.

[53:48.27 - 53:49.95] SPEAKER_A
Okay, we're not going to be able to.

[53:50.43 - 53:52.99] SPEAKER_A
Okay, we're not going to be able to just stare it down, but.

[53:55.20 - 53:59.04] SPEAKER_A
Well, let me try Expo basically just at the zeroth element and Expo 2 at the zeroth element.

[53:59.04 - 54:00.24] SPEAKER_A
So just the first batch.

[54:00.40 - 54:04.24] SPEAKER_A
And we should see that this and that should be identical, which they are.

[54:05.44 - 54:05.84] SPEAKER_A
Right.

[54:05.84 - 54:06.88] SPEAKER_A
So what happened here?

[54:07.20 - 54:14.08] SPEAKER_A
The trick is we were able to use batched matrix multiply to do this aggregation, really.

[54:14.48 - 54:16.24] SPEAKER_A
And it's a weighted aggregation.

[54:16.56 - 54:20.71] SPEAKER_A
And the weights are specified in this t by t array.

[54:21.27 - 54:23.19] SPEAKER_A
And we're basically doing weighted sums.

[54:23.75 - 54:28.71] SPEAKER_A
And these weighted sums are according to the weights inside here.

[54:28.79 - 54:31.27] SPEAKER_A
They take on sort of this triangular form.

[54:32.07 - 54:40.47] SPEAKER_A
And so that means that a token at the t dimension will only get sort of information from the tokens preceding it.

[54:40.55 - 54:41.83] SPEAKER_A
So that's exactly what we want.

[54:42.15 - 54:47.20] SPEAKER_A
And finally, I would like to rewrite it in one more way and we're going to see why that's useful.

[54:48.08 - 54:51.84] SPEAKER_A
So this is the third version and it's also identical to the first and second.

[54:52.32 - 54:53.72] SPEAKER_A
But let me talk through it.

[54:53.72 - 54:54.88] SPEAKER_A
It uses softmax.

[54:55.84 - 55:01.76] SPEAKER_A
So trill here is this matrix, lower triangular ones.

[55:02.72 - 55:04.80] SPEAKER_A
Wei begins as all zero.

[55:06.16 - 55:06.72] SPEAKER_A
Okay?

[55:06.72 - 55:09.60] SPEAKER_A
So if I just print wei in the beginning, it's all zero.

[55:10.40 - 55:13.69] SPEAKER_A
Then, then I used masked fill.

[55:14.17 - 55:17.49] SPEAKER_A
So what this is doing is weight masked fill.

[55:17.49 - 55:18.29] SPEAKER_A
It's all zeros.

[55:18.29 - 55:24.81] SPEAKER_A
And I'm saying for all the elements where trill is equal to equals zero, make them be negative infinity.

[55:25.53 - 55:28.97] SPEAKER_A
So all the elements where trill is zero will become negative infinity.

[55:28.97 - 55:31.13] SPEAKER_A
Now, so this is what we get.

[55:32.09 - 55:34.97] SPEAKER_A
And then the final line here is softmax.

[55:37.46 - 55:40.82] SPEAKER_A
So if I take a softmax along every single so dim is negative one.

[55:40.82 - 55:45.46] SPEAKER_A
So along every single row, if I do a softmax, what is that going to do?

[55:47.54 - 55:53.70] SPEAKER_A
Well, softmax is also like a normalization operation, right?

[55:54.50 - 55:57.46] SPEAKER_A
And so spoiler alert, you get the exact same matrix.

[55:58.98 - 56:04.98] SPEAKER_A
Let me bring back the softmax and recall that in softmax we're going to exponentiate every single one of these.

[56:05.89 - 56:07.57] SPEAKER_A
And then we're going to divide by the sum.

[56:08.21 - 56:16.61] SPEAKER_A
And so if we exponentiate every single element here, we're going to get a one, and here we're going to get basically 00,000 everywhere else.

[56:17.01 - 56:25.09] SPEAKER_A
And then when we normalize, we just get one here we're going to get one, one and then zeros, and then softmax will again divide.

[56:25.17 - 56:27.73] SPEAKER_A
And this will give us 0.5, 0.5 and so on.

[56:28.13 - 56:32.67] SPEAKER_A
And so this is also the same way to produce this mask.

[56:33.31 - 56:43.87] SPEAKER_A
Now the reason that this is a bit more interesting and the reason we're going to end up using it in self attention is that these weights here begin with zero.

[56:43.95 - 56:47.63] SPEAKER_A
And you can think of this as like an interaction strength or like an affinity.

[56:48.35 - 56:55.87] SPEAKER_A
So basically it's telling us how much of each token from the past do we want to aggregate and average up.

[56:56.99 - 57:03.80] SPEAKER_A
And, and then this line is saying tokens from the past cannot communicate by setting them to negative infinity.

[57:03.80 - 57:07.08] SPEAKER_A
We're saying that we will not aggregate anything from those tokens.

[57:08.28 - 57:13.80] SPEAKER_A
And so basically this then goes through softmax and through the weighted, and this is the aggregation through matrix multiplication.

[57:14.92 - 57:21.88] SPEAKER_A
And so what this is now is you can think of these as these zeros are currently just set by us to be zero.

[57:22.28 - 57:31.03] SPEAKER_A
But a quick preview is that these affinities between the tokens are not going to be just constant at zero, they're going to be data dependent.

[57:31.11 - 57:33.35] SPEAKER_A
These tokens are going to start looking at each other.

[57:33.59 - 57:36.87] SPEAKER_A
And some tokens will find other tokens more or less interesting.

[57:37.51 - 57:42.63] SPEAKER_A
And depending on what their values are, they're going to find each other interesting to different amounts.

[57:42.63 - 57:44.63] SPEAKER_A
And I'm going to call those affinities, I think.

[57:45.19 - 57:50.15] SPEAKER_A
And then here we are saying the future cannot communicate with the past, we're going to clamp them.

[57:51.15 - 57:57.95] SPEAKER_A
And then when we normalize and sum, we're going to aggregate sort of their values depending on how interesting they find each other.

[57:58.35 - 58:00.27] SPEAKER_A
And so that's the preview for self attention.

[58:00.83 - 58:14.91] SPEAKER_A
And basically, long story short from this entire section is that you can do weighted aggregations of your past elements by using matrix multiplication of a lower triangular fashion.

[58:15.47 - 58:22.54] SPEAKER_A
And then the elements here in the lower triangular part are telling you how much of each element fuses into this position.

[58:23.34 - 58:26.46] SPEAKER_A
So we're going to use this trick now to develop the self attention block.

[58:26.94 - 58:30.70] SPEAKER_A
So first let's get some quick preliminaries out of the way first.

[58:30.70 - 58:34.86] SPEAKER_A
The thing I'm kind of bothered by is that you see how we're passing in vocab size into the constructor.

[58:34.86 - 58:39.34] SPEAKER_A
There's no need to do that because vocab size is already defined up top as a global variable.

[58:39.42 - 58:41.10] SPEAKER_A
So there's no need to pass this stuff around.

[58:42.54 - 58:56.79] SPEAKER_A
Next, what I want to do is I don't want to actually create, I want to create like a level of indirection here where we don't directly go to the embedding for the logits, but instead we go through this intermediate phase because we're going to start making that bigger.

[58:57.19 - 58:59.91] SPEAKER_A
So let me introduce a new variable, N embed.

[59:00.79 - 59:03.03] SPEAKER_A
It's short for number of embedding dimensions.

[59:03.59 - 59:08.47] SPEAKER_A
So N embed here will be say, 32.

[59:08.95 - 59:11.43] SPEAKER_A
That was a suggestion from GitHub Copilot, by the way.

[59:11.99 - 59:14.23] SPEAKER_A
It also suggests 32, which is a good number.

[59:15.35 - 59:18.87] SPEAKER_A
So this is an embedding table and only 32 dimensional embeddings.

[59:19.99 - 59:22.79] SPEAKER_A
So then here, this is not going to give us logits directly.

[59:23.11 - 59:25.35] SPEAKER_A
Instead this is going to give us token embeddings.

[59:25.75 - 59:26.95] SPEAKER_A
That's what I'm going to call it.

[59:27.03 - 59:31.27] SPEAKER_A
And then to go from the token embeddings to the logits, we're going to need a linear layer.

[59:31.51 - 59:39.13] SPEAKER_A
So self lmhead, let's call it short for language modeling, head is nn linear from N embed head to vocap size.

[59:39.69 - 59:44.97] SPEAKER_A
And then when we swing over here, we're actually going to get the logits by exactly what the copilot says.

[59:46.01 - 59:50.57] SPEAKER_A
Now we have to be careful here because this C and this C are not equal.

[59:51.45 - 59:54.09] SPEAKER_A
This is N embed C and this is VOCAP size.

[59:55.05 - 01:00:03.21] SPEAKER_A
So let's just say that N embed is equal to C and then this just creates one spurious layer of interaction through a linear layer.

[01:00:03.86 - 01:00:05.46] SPEAKER_A
But this should basically run.

[01:00:12.42 - 01:00:18.34] SPEAKER_A
So we see that this runs and this currently looks kind of spurious, but we're going to build on top of this.

[01:00:18.74 - 01:00:27.46] SPEAKER_A
Now next up, so far we've taken these indices and we've encoded them based on the identity of the tokens inside idx.

[01:00:28.02 - 01:00:34.07] SPEAKER_A
The next thing that people very often do, they is that we're not just encoding the identity of these tokens, but also their position.

[01:00:34.87 - 01:00:37.99] SPEAKER_A
So we're going to have a second position embedding table here.

[01:00:38.15 - 01:00:43.67] SPEAKER_A
So self position embedding table is an embedding of block size by N embed.

[01:00:43.91 - 01:00:48.63] SPEAKER_A
And so each position from 0 to block size minus 1 will also get its own embedding vector.

[01:00:49.43 - 01:00:53.91] SPEAKER_A
And then here first let me decode B t from IDX shape.

[01:00:55.52 - 01:00:59.28] SPEAKER_A
And then here we're also going to have a posembedding which is the positional embedding.

[01:00:59.28 - 01:01:01.12] SPEAKER_A
And these are, this is torch arrange.

[01:01:01.60 - 01:01:05.20] SPEAKER_A
So this will be basically just integers from 0 to T minus 1.

[01:01:06.00 - 01:01:20.80] SPEAKER_A
And all of those integers from 0 to T minus 1 get embedded through the table to create a T by C. And then here this gets renamed to just say x and x will be the addition of the token embeddings with the positional embeddings.

[01:01:21.93 - 01:01:31.61] SPEAKER_A
And here the broadcasting node will work out so B t x c plus t X C. This gets right aligned, a new dimension of one gets added and it gets broadcasted across batch.

[01:01:32.81 - 01:01:38.89] SPEAKER_A
So at this point X holds not just the token identities but the positions at which these tokens occur.

[01:01:39.45 - 01:01:43.45] SPEAKER_A
And this is currently not that useful because of course we just have a simple BIGRAM model.

[01:01:43.45 - 01:01:46.81] SPEAKER_A
So it doesn't matter if you're on the fifth position, the second position or wherever.

[01:01:47.11 - 01:01:49.11] SPEAKER_A
It's all translation invariant at this stage.

[01:01:49.67 - 01:01:51.43] SPEAKER_A
So this information currently wouldn't help.

[01:01:51.99 - 01:01:55.67] SPEAKER_A
But as we work on the self attention block, we'll see that this starts to matter.

[01:01:59.75 - 01:02:01.99] SPEAKER_A
Okay, so now we get the crux of self attention.

[01:02:02.23 - 01:02:04.43] SPEAKER_A
So this is probably the most important part of this video.

[01:02:04.43 - 01:02:10.55] SPEAKER_A
To understand we're going to implement a small self attention for a single individual head as they're called.

[01:02:11.11 - 01:02:12.95] SPEAKER_A
So we start off with where we were.

[01:02:13.37 - 01:02:14.65] SPEAKER_A
So all of this code is familiar.

[01:02:15.53 - 01:02:20.09] SPEAKER_A
So right now I'm working with an example where I change the number of channels from 2 to 32.

[01:02:20.09 - 01:02:30.25] SPEAKER_A
So we have a 4 by 8 arrangement of tokens and the information at each token is currently 32 dimensional, but we just are working with random numbers.

[01:02:31.21 - 01:02:42.36] SPEAKER_A
Now we saw here that the code as we had it before does a simple weight simple average of all the past tokens and the current token.

[01:02:42.44 - 01:02:46.68] SPEAKER_A
So it's just the previous information and current information is just being mixed together in an average.

[01:02:47.16 - 01:02:49.16] SPEAKER_A
And that's what this code currently achieves.

[01:02:49.40 - 01:02:57.08] SPEAKER_A
And it does so by creating this lower triangular structure which allows us to mask out this weight matrix that we create.

[01:02:57.96 - 01:03:00.52] SPEAKER_A
So we mask it out and then we normalize it.

[01:03:00.68 - 01:03:09.91] SPEAKER_A
And currently when we initialize the affinities between all the different sort of tokens or nodes, I'm going to use those terms interchangeably.

[01:03:10.63 - 01:03:21.99] SPEAKER_A
So when we initialize the affinities between all the different tokens to be zero, then we see that way gives us this structure where every single row has these uniform numbers.

[01:03:22.31 - 01:03:28.71] SPEAKER_A
And so that's what then in this matrix multiply makes it so that we're doing a simple average.

[01:03:29.59 - 01:03:39.76] SPEAKER_A
Now we don't actually want this, this to be all uniform because different tokens will find different other tokens more or less interesting.

[01:03:39.76 - 01:03:41.56] SPEAKER_A
And we want that to be data dependent.

[01:03:41.56 - 01:03:50.28] SPEAKER_A
So for example, if I'm a vowel, then maybe I'm looking for consonants in my past and maybe I want to know what those consonants are and I want that information to flow to me.

[01:03:51.16 - 01:03:56.20] SPEAKER_A
And so I want to now gather information from the past, but I want to do it in a data dependent way.

[01:03:56.28 - 01:03:58.00] SPEAKER_A
And this is the problem that self attention solves.

[01:03:59.27 - 01:04:01.91] SPEAKER_A
Now the way Self attention solves this is the following.

[01:04:02.47 - 01:04:08.07] SPEAKER_A
Every single node or every single token at each position will emit two vectors.

[01:04:08.55 - 01:04:12.15] SPEAKER_A
It will emit a query and it will emit a key.

[01:04:13.59 - 01:04:17.67] SPEAKER_A
Now the query vector roughly speaking is what am I looking for?

[01:04:18.39 - 01:04:21.51] SPEAKER_A
And the key vector roughly speaking is what do I contain?

[01:04:22.71 - 01:04:32.08] SPEAKER_A
And then the, the way we get affinities between these tokens now in a sequence is we basically just do a dot product between the keys and the queries.

[01:04:32.96 - 01:04:40.72] SPEAKER_A
So my query dot products with all the keys of all the other tokens and that dot product now becomes way.

[01:04:42.88 - 01:04:55.85] SPEAKER_A
And so if the key and the query are sort of aligned, they will interact to a very high amount and then I will get to learn more about that specific token as opposed to any other token in the sequence.

[01:04:56.17 - 01:04:57.05] SPEAKER_A
So let's implement this.

[01:04:57.05 - 01:04:57.37] SPEAKER_A
Now.

[01:05:01.53 - 01:05:06.73] SPEAKER_A
We're going to implement a single what's called head of self attention.

[01:05:08.01 - 01:05:09.21] SPEAKER_A
So this is just one head.

[01:05:09.45 - 01:05:12.73] SPEAKER_A
There's a hyperparameter involved with these heads which is the head size.

[01:05:13.37 - 01:05:18.19] SPEAKER_A
And then here I'm initializing linear modules and I'm using bias equals false.

[01:05:18.19 - 01:05:21.67] SPEAKER_A
So these are just going to apply matrix multiply with some fixed weights.

[01:05:22.55 - 01:05:29.75] SPEAKER_A
And now let me produce a key and Q K and Q by forwarding these modules on X.

[01:05:30.95 - 01:05:39.99] SPEAKER_A
So the size of this will now become b t by 16 because that is the head size and the same here B by T by 16.

[01:05:45.84 - 01:05:47.04] SPEAKER_A
So this being the head size.

[01:05:47.60 - 01:05:59.60] SPEAKER_A
So you see here that when I forward this linear on top of my X, all the tokens in all the positions in the B by T arrangement, all of them in parallel and independently produce a key and a query.

[01:05:59.68 - 01:06:01.28] SPEAKER_A
So no communication has happened yet.

[01:06:02.40 - 01:06:07.20] SPEAKER_A
But the communication comes now all the queries will dot product with all the keys.

[01:06:08.71 - 01:06:15.83] SPEAKER_A
So basically what we want is we want way now or the affinities between these to be query multiplying key.

[01:06:16.39 - 01:06:19.15] SPEAKER_A
But we have to be careful with we can't matrix multiply this.

[01:06:19.15 - 01:06:26.63] SPEAKER_A
We actually need to transpose K, but we have to be also careful because these are when you have the bash dimension.

[01:06:26.79 - 01:06:33.43] SPEAKER_A
So in particular we want to transpose the last two dimensions, dimension negative 1 and dimension negative 2.

[01:06:34.14 - 01:06:36.30] SPEAKER_A
So negative 2, negative 1.

[01:06:37.42 - 01:06:54.78] SPEAKER_A
And so this matrix multiply now will basically do the b t by 16 matrix multiplies b by 16 by t to give us B by T by T. Right.

[01:06:56.14 - 01:07:01.65] SPEAKER_A
So for every row of B we're now going to have a T square matrix giving us the affinities.

[01:07:01.89 - 01:07:03.25] SPEAKER_A
And these are now the way.

[01:07:03.89 - 01:07:09.01] SPEAKER_A
So they're not zeros, they are now coming from this dot product between the keys and the queries.

[01:07:09.81 - 01:07:12.29] SPEAKER_A
So this can now run, I can run this.

[01:07:13.09 - 01:07:19.57] SPEAKER_A
And the weighted aggregation now is a function in a data band and manner between the keys and queries of these nodes.

[01:07:20.29 - 01:07:21.97] SPEAKER_A
So just inspecting what happened here.

[01:07:23.81 - 01:07:32.62] SPEAKER_A
The way to takes on this form and you see that before we was just a constant, so it was applied in the same way to all the batch elements.

[01:07:32.94 - 01:07:41.54] SPEAKER_A
But now every single batch elements will have different sort of way because every single batch element contains different tokens at different positions.

[01:07:41.54 - 01:07:43.26] SPEAKER_A
And so this is not data dependent.

[01:07:44.14 - 01:07:50.70] SPEAKER_A
So when we look at just the zeroth row, for example, in the input, these are the weights that came out.

[01:07:51.06 - 01:07:53.38] SPEAKER_A
And so you can see now that they're not just exactly uniform.

[01:07:54.90 - 01:07:59.22] SPEAKER_A
And in particular, as an example here, for the last row, this was the eighth token.

[01:07:59.22 - 01:08:03.54] SPEAKER_A
And the eighth token knows what content it has and it knows at what position it's in.

[01:08:04.02 - 01:08:08.34] SPEAKER_A
And now the eighth token based on that creates a query.

[01:08:08.42 - 01:08:12.58] SPEAKER_A
Hey, I'm looking for this kind of stuff, I'm a vowel, I'm on the eighth position.

[01:08:12.58 - 01:08:15.38] SPEAKER_A
I'm looking for any consonants at positions up to four.

[01:08:16.51 - 01:08:24.35] SPEAKER_A
And then all the nodes get to emit keys and maybe one of the channels could be I am a consonant and I am in a position up to 4.

[01:08:25.07 - 01:08:28.99] SPEAKER_A
And that key would have a high number in that specific channel.

[01:08:29.15 - 01:08:33.79] SPEAKER_A
And that's how the query and the key, when they dot product, they can find each other and create a high affinity.

[01:08:34.51 - 01:08:48.52] SPEAKER_A
And when they have a high affinity, like say this token was pretty interesting to this eighth token when they have a high affinity, then through the softmax I will end up aggregating a lot of its information into my position.

[01:08:49.08 - 01:08:51.24] SPEAKER_A
And so I'll get to learn a lot about it.

[01:08:52.76 - 01:08:57.56] SPEAKER_A
Now just this, we're looking at way after this has already happened.

[01:08:59.24 - 01:09:00.92] SPEAKER_A
Let me erase this operation as well.

[01:09:00.92 - 01:09:05.72] SPEAKER_A
So let me erase the masking and the softmax, just to show you the under the hood internals and how that works.

[01:09:06.52 - 01:09:10.91] SPEAKER_A
So without the masking internal, the softmax way comes out like this, right?

[01:09:10.91 - 01:09:18.71] SPEAKER_A
This is the outputs of the dot products and these are the raw outputs and they take on values from minus, you know, 2 to positive 2, etc.

[01:09:19.83 - 01:09:23.67] SPEAKER_A
So that's the raw interactions and raw affinities between all the nodes.

[01:09:24.23 - 01:09:31.11] SPEAKER_A
But now if I'm a, if I'm a fifth node, I will not want to aggregate anything from the sixth node, seventh node and the eighth node.

[01:09:31.35 - 01:09:36.67] SPEAKER_A
So actually we use the upper triangular masking, so those are not allowed to communicate.

[01:09:38.27 - 01:09:45.67] SPEAKER_A
And now we actually want to have a nice distribution so we don't want to aggregate minus 0.11 of this node.

[01:09:45.67 - 01:09:46.35] SPEAKER_A
That's crazy.

[01:09:46.59 - 01:09:50.99] SPEAKER_A
So instead we exponentiate and normalize and now we get a nice distribution that sums to one.

[01:09:51.47 - 01:09:57.47] SPEAKER_A
And this is telling us now in a data dependent manner how much of information to aggregate from any of these tokens in the past.

[01:09:59.80 - 01:10:04.52] SPEAKER_A
So that's way and it's not zeros anymore, but it's calculated in this way.

[01:10:04.92 - 01:10:14.44] SPEAKER_A
Now there's one more part to a single self attention head and that is that when we do the aggregation, we don't actually aggregate the tokens exactly.

[01:10:14.76 - 01:10:19.16] SPEAKER_A
We aggregate, we produce one more value here and we call that the value.

[01:10:21.24 - 01:10:24.76] SPEAKER_A
So in the same way that we produced key and query, we're also going to create a value.

[01:10:26.13 - 01:10:38.53] SPEAKER_A
And then here we don't aggregate X, we calculate a V which is just achieved by propagating this linear on top of X again.

[01:10:38.93 - 01:10:48.53] SPEAKER_A
And then we output weight multiplied by V. So V is the elements that we aggregate or the vector that we aggregate instead of the raw X.

[01:10:49.73 - 01:10:56.76] SPEAKER_A
And now of course this will make it so that the output here of the single head will, will be 16 dimensional because that is the head size.

[01:10:58.36 - 01:11:03.56] SPEAKER_A
So you can think of X as kind of like private information to this token, if you, if you think about it that way.

[01:11:03.72 - 01:11:05.80] SPEAKER_A
So X is kind of private to this token.

[01:11:05.80 - 01:11:12.52] SPEAKER_A
So I'm a fifth token and I have some identity and my information is kept in vector X.

[01:11:13.08 - 01:11:22.93] SPEAKER_A
And now for the purposes of the single head, here's what I'm interested in, here's what I have and if you find me interesting, here's what I will communicate to you.

[01:11:23.09 - 01:11:30.69] SPEAKER_A
And that's stored in V. And so V is the thing that gets aggregated for the purposes of this single head between the different nodes.

[01:11:31.65 - 01:11:35.33] SPEAKER_A
And that's basically the self attention mechanism.

[01:11:36.37 - 01:11:37.33] SPEAKER_A
This is what it does.

[01:11:38.05 - 01:11:41.17] SPEAKER_A
There are a few notes that I would like to make about attention.

[01:11:41.73 - 01:11:44.85] SPEAKER_A
Number one, attention is a communication mechanism.

[01:11:45.26 - 01:11:53.58] SPEAKER_A
You can really think about it as a communication mechanism where you have a number of nodes in a directed graph where basically you have edges pointed between nodes like this.

[01:11:54.78 - 01:12:03.74] SPEAKER_A
And what happens is every node has some vector of information and it gets to aggregate information via a weighted sum from all of the nodes that point to it.

[01:12:04.70 - 01:12:06.74] SPEAKER_A
And this is done in a data dependent manner.

[01:12:06.74 - 01:12:10.30] SPEAKER_A
So depending on whatever data is actually stored at each node at any point in time.

[01:12:11.51 - 01:12:13.95] SPEAKER_A
Now our graph doesn't look like this.

[01:12:13.95 - 01:12:15.59] SPEAKER_A
Our graph has a different structure.

[01:12:15.67 - 01:12:20.39] SPEAKER_A
We have eight nodes because the block size is eight and there's always eight tokens.

[01:12:21.19 - 01:12:24.23] SPEAKER_A
And the first node is only pointed to by itself.

[01:12:24.63 - 01:12:32.87] SPEAKER_A
The second node is pointed to by the first node and itself all the way up to the eighth node, which is pointed to by all the previous nodes and itself.

[01:12:33.67 - 01:12:40.71] SPEAKER_A
And so that's the structure that our directed graph has or happens, happens to have in an autoregressive sort of scenario like language modeling.

[01:12:41.11 - 01:12:46.63] SPEAKER_A
But in principle, attention can be applied to any arbitrary directed graph, and it's just a communication mechanism between the nodes.

[01:12:47.11 - 01:12:50.23] SPEAKER_A
The second note is that notice that there's no notion of space.

[01:12:50.87 - 01:12:55.03] SPEAKER_A
So attention simply acts over, like, a set of vectors in this graph.

[01:12:55.35 - 01:12:59.03] SPEAKER_A
And so by default, these nodes have no idea where they are positioned in the space.

[01:12:59.11 - 01:13:08.22] SPEAKER_A
And that's why we need to encode them positionally and sort of give them some information that is anchored to a specific position so that they sort of know where they are.

[01:13:08.54 - 01:13:21.10] SPEAKER_A
And this is different than, for example, from convolution, because if you run, for example, a convolution operation over some input, there is a very specific sort of layout of the information in space, and the convolutional filters sort of act in space.

[01:13:21.58 - 01:13:24.46] SPEAKER_A
And so it's not like inattention.

[01:13:24.78 - 01:13:27.34] SPEAKER_A
Inattention is just a set of vectors out there in space.

[01:13:27.66 - 01:13:28.62] SPEAKER_A
They communicate.

[01:13:28.62 - 01:13:40.15] SPEAKER_A
And if you want them to have a notion of space, you need to specifically add it, which is what we've done when we calculated the positional encodings and added that information to the vectors.

[01:13:40.15 - 01:13:46.87] SPEAKER_A
The next thing that I hope is very clear is that the elements across the batch dimension, which are independent examples, never talk to each other.

[01:13:46.87 - 01:13:48.31] SPEAKER_A
They're always processed independently.

[01:13:48.55 - 01:13:55.03] SPEAKER_A
And this is a batched matrix multiply that applies basically a matrix multiplication kind of in parallel across the batch dimension.

[01:13:55.27 - 01:14:05.57] SPEAKER_A
So maybe it would be more accurate to say that in this analogy of a directed graph, we really have, because the batch size is four, we really have four separate pools of eight nodes.

[01:14:05.57 - 01:14:07.33] SPEAKER_A
And those eight nodes only talk to each other.

[01:14:07.33 - 01:14:13.45] SPEAKER_A
But in total, there's like 32 nodes that are being processed, but there's sort of four separate pools of eight.

[01:14:13.53 - 01:14:14.65] SPEAKER_A
You can look at it that way.

[01:14:15.37 - 01:14:26.11] SPEAKER_A
The next note is that here in the case of language modeling, we have this specific structure of directed graph where the future tokens will not communicate to the past tokens.

[01:14:26.90 - 01:14:29.94] SPEAKER_A
But this doesn't necessarily have to be the constraint in the general case.

[01:14:30.34 - 01:14:36.10] SPEAKER_A
And in fact, in many cases, you may want to have all of the nodes talk to each other fully.

[01:14:36.50 - 01:14:41.94] SPEAKER_A
So as an example, if you're doing sentiment analysis or something like that with a transformer, you might have A number of tokens.

[01:14:42.02 - 01:14:48.50] SPEAKER_A
And you may want to have them all talk to each other fully because later you are predicting, for example, the sentiment of the sentence.

[01:14:48.90 - 01:14:51.38] SPEAKER_A
And so it's okay for these nodes to talk to each other.

[01:14:52.03 - 01:14:56.11] SPEAKER_A
And so in those cases you will use an encoder block of self attention.

[01:14:56.67 - 01:15:04.27] SPEAKER_A
And all it means that it's an encoder block is that you will delete this line of code, allowing all the nodes to completely talk to each other.

[01:15:04.59 - 01:15:07.55] SPEAKER_A
What we're implementing here is sometimes called a decoder block.

[01:15:07.95 - 01:15:14.27] SPEAKER_A
And it's called a decoder because it is sort of like decoding language.

[01:15:14.35 - 01:15:24.93] SPEAKER_A
And it's got this autoregressive format where you have to mask with the triangular matrix so that nodes from the future never talk to the past because they would give away the answer.

[01:15:25.41 - 01:15:29.65] SPEAKER_A
And so basically in encoder blocks you would delete this, allow all the nodes to talk.

[01:15:29.81 - 01:15:30.97] SPEAKER_A
In decoder blocks.

[01:15:30.97 - 01:15:34.37] SPEAKER_A
This will always be present so that you have this triangular structure.

[01:15:34.77 - 01:15:36.89] SPEAKER_A
But both are allowed and attention doesn't care.

[01:15:36.89 - 01:15:39.49] SPEAKER_A
Attention supports arbitrary connectivity between nodes.

[01:15:39.81 - 01:15:45.09] SPEAKER_A
The next thing I wanted to comment on is you keep hearing me say attention, self attention, et cetera.

[01:15:45.23 - 01:15:46.95] SPEAKER_A
There's actually also something called cross attention.

[01:15:46.95 - 01:15:47.87] SPEAKER_A
What is the difference?

[01:15:48.99 - 01:16:00.43] SPEAKER_A
So basically the reason this attention is self attention is because the keys, queries and the values are all coming from the same source from X.

[01:16:01.07 - 01:16:04.19] SPEAKER_A
So the same source X produces keys, queries and values.

[01:16:04.43 - 01:16:06.35] SPEAKER_A
So these nodes are self attending.

[01:16:06.83 - 01:16:09.71] SPEAKER_A
But in principle attention is much more general than that.

[01:16:10.03 - 01:16:25.13] SPEAKER_A
So for example, in encoder decoder transformers you can have a case where the queries are produced from X, but the keys and the values come from a whole separate external source and sometimes from encoder blocks that encode some context that we'd like to condition on.

[01:16:25.45 - 01:16:28.89] SPEAKER_A
And so the keys and the values will actually come from a whole separate source.

[01:16:28.89 - 01:16:30.41] SPEAKER_A
Those are nodes on the side.

[01:16:30.73 - 01:16:34.57] SPEAKER_A
And here we're just producing queries and we're reading off information from the side.

[01:16:35.37 - 01:16:43.46] SPEAKER_A
So cross attention is used when there's a separate source of nodes we'd like to pull information from into our nodes.

[01:16:43.78 - 01:16:44.82] SPEAKER_A
And it's self attention.

[01:16:44.82 - 01:16:47.70] SPEAKER_A
If we just have nodes that would like to look at each other and talk to each other.

[01:16:48.34 - 01:16:56.50] SPEAKER_A
So this attention here happens to be self attention, but in principle attention is a lot more general.

[01:16:56.74 - 01:17:00.54] SPEAKER_A
Okay, and the last note at this stage is if we come to the attention is all you need.

[01:17:00.54 - 01:17:01.14] SPEAKER_A
Paper here.

[01:17:01.38 - 01:17:02.98] SPEAKER_A
We've already implemented attention.

[01:17:03.06 - 01:17:08.96] SPEAKER_A
So given query, key and value, we've multiplied the query and a key, we've soft maxed it.

[01:17:08.96 - 01:17:11.04] SPEAKER_A
And then we are aggregating the values.

[01:17:11.60 - 01:17:16.32] SPEAKER_A
There's one more thing that we're missing here, which is the dividing by one over square root of the head size.

[01:17:16.40 - 01:17:18.00] SPEAKER_A
The decay here is the head size.

[01:17:18.40 - 01:17:19.28] SPEAKER_A
Why are they doing this?

[01:17:19.28 - 01:17:20.00] SPEAKER_A
Why is this important?

[01:17:20.88 - 01:17:26.64] SPEAKER_A
So they call it a scaled attention and it's kind of like an important normalization to basically have.

[01:17:27.76 - 01:17:41.30] SPEAKER_A
The problem is if you have unit Gaussian inputs, so zero mean unit variance, K and Q are unit Gaussian and if you just do weigh naively, then you see that your weight actually will be the variance will be on the order of head size, which in our case is 16.

[01:17:42.34 - 01:17:51.70] SPEAKER_A
But if you multiply by one over head size square root, so this is square root and this is one over, then the variance of Wei will be one, so it will be preserved.

[01:17:52.82 - 01:17:53.86] SPEAKER_A
Now why is this important?

[01:17:54.50 - 01:17:58.78] SPEAKER_A
You'll notice that way here will feed into softmax.

[01:17:59.58 - 01:18:04.30] SPEAKER_A
And so it's really important, especially at initialization that way be fairly diffuse.

[01:18:04.70 - 01:18:11.58] SPEAKER_A
So in our case here, we sort of lucked out here and Wei had a fairly diffuse numbers here.

[01:18:11.66 - 01:18:13.98] SPEAKER_A
So like this.

[01:18:14.38 - 01:18:23.78] SPEAKER_A
Now the problem is that because of softmax, if way takes on very positive and very negative numbers inside it, softmax will actually converge towards one hot vectors.

[01:18:24.18 - 01:18:25.78] SPEAKER_A
And so I can illustrate that here.

[01:18:28.10 - 01:18:34.74] SPEAKER_A
Say we are applying softmax to a tensor of values that are very close to zero, then we're going to get a diffuse thing out of softmax.

[01:18:35.46 - 01:18:46.58] SPEAKER_A
But the moment I take the exact same thing and I start sharpening it, making it bigger by multiplying these numbers by eight, for example, you'll see that the softmax will start to sharpen and in fact it will sharpen towards the max.

[01:18:46.74 - 01:18:49.54] SPEAKER_A
So it will sharpen towards whatever number here is the the highest.

[01:18:50.18 - 01:18:56.74] SPEAKER_A
And so basically we don't want these values to be too extreme, especially at initialization, otherwise softmax will be way too peaky.

[01:18:56.98 - 01:19:01.98] SPEAKER_A
And you're basically aggregating information from like a single node.

[01:19:01.98 - 01:19:04.62] SPEAKER_A
Every node just aggregates information from a single other node.

[01:19:04.62 - 01:19:06.90] SPEAKER_A
That's not what we want, especially at initialization.

[01:19:07.30 - 01:19:11.38] SPEAKER_A
And so the scaling is used just to control the variance at initialization.

[01:19:11.86 - 01:19:17.04] SPEAKER_A
Okay, so having said all that, let's now take our attention knowledge and let's take it for a spin.

[01:19:18.16 - 01:19:23.36] SPEAKER_A
So here in the code I've created this head module and implements a single head of self attention.

[01:19:24.08 - 01:19:28.88] SPEAKER_A
So you give it a head size and then here it creates the key query and the value linear layers.

[01:19:29.20 - 01:19:31.20] SPEAKER_A
Typically people don't use biases in these.

[01:19:32.32 - 01:19:35.60] SPEAKER_A
So those are the linear projections that we're going to apply to all of our nodes.

[01:19:36.40 - 01:19:38.96] SPEAKER_A
Now here I'm creating this trill variable.

[01:19:39.20 - 01:19:41.12] SPEAKER_A
Trill is not a parameter of the module.

[01:19:41.35 - 01:19:49.35] SPEAKER_A
So in sort of Pytorch naming conventions, this is called a buffer, it's not a parameter and you have to call it, you have to assign it to the module using a register buffer.

[01:19:49.67 - 01:19:53.83] SPEAKER_A
So that creates the trill, the lower triangular matrix.

[01:19:54.31 - 01:19:56.91] SPEAKER_A
And when we're given the input X, this should look very familiar.

[01:19:56.91 - 01:20:05.59] SPEAKER_A
Now we calculate the keys, the queries, we calculate the attention scores in sideway, we normalize it so we're using scaled attention here.

[01:20:06.23 - 01:20:08.89] SPEAKER_A
Then we make sure that future doesn't communicate with the path.

[01:20:09.68 - 01:20:15.12] SPEAKER_A
So this makes it a decoder block and then softmax and then aggregate the value and output.

[01:20:16.40 - 01:20:22.00] SPEAKER_A
Then here in the language model I'm creating a head in the constructor and I'm calling it self attention head.

[01:20:22.40 - 01:20:26.96] SPEAKER_A
And the head size I'm going to keep as the same and embed just for now.

[01:20:28.40 - 01:20:44.25] SPEAKER_A
And then here once we've encoded the information with the token embeddings and the position embeddings, simply going to feed it into the self attention head and then the output of that is going to go into the decoder language modeling head and create the logits.

[01:20:44.33 - 01:20:49.81] SPEAKER_A
So this is sort of the simplest way to plug in a self attention component into our network.

[01:20:49.81 - 01:21:13.68] SPEAKER_A
Right now I had to make one more change which is that here in the generate we have to make sure that our IDX that we feed into the model because now we're using positional embeddings, we can never have more than block size coming in because if IDX is more than block size, then our position embedding table is going to run out of scope because it only has embeddings for up to block size.

[01:21:14.24 - 01:21:24.64] SPEAKER_A
And so therefore I added some code here to crop the context that we're going to feed into self so that we never pass in more than block size elements.

[01:21:25.69 - 01:21:26.53] SPEAKER_A
So those are the changes.

[01:21:26.53 - 01:21:27.77] SPEAKER_A
And let's now train the network.

[01:21:27.93 - 01:21:35.13] SPEAKER_A
Okay, so I also came up to the script here and I decreased the learning rate because the self attention can't tolerate very very high learning rates.

[01:21:35.53 - 01:21:38.97] SPEAKER_A
And then I also increased number of iterations because the learning rate is lower.

[01:21:39.21 - 01:21:44.89] SPEAKER_A
And then I trained it and previously we were only able to get to up to 2.5 and now we are down to 2.4.

[01:21:45.21 - 01:21:49.29] SPEAKER_A
So we definitely see a little bit of an improvement from 2.5 to 2.4 roughly.

[01:21:49.69 - 01:21:51.45] SPEAKER_A
But the text is still not amazing.

[01:21:52.26 - 01:21:59.14] SPEAKER_A
So clearly the self attention head is Doing some useful communication, but we still have a long way to go.

[01:21:59.22 - 01:22:01.86] SPEAKER_A
Okay, so now we've implemented the scale product attention.

[01:22:02.02 - 01:22:06.66] SPEAKER_A
Now next up in the attention is all you need paper, there's something called multi head attention.

[01:22:06.90 - 01:22:08.42] SPEAKER_A
And what is multi head attention?

[01:22:08.82 - 01:22:13.22] SPEAKER_A
It's just applying multiple attentions in parallel and concatenating the results.

[01:22:14.02 - 01:22:15.94] SPEAKER_A
So they have a little bit of diagram here.

[01:22:16.10 - 01:22:17.62] SPEAKER_A
I don't know if this is super clear.

[01:22:18.36 - 01:22:21.08] SPEAKER_A
It's really just multiple attentions in parallel.

[01:22:21.72 - 01:22:24.28] SPEAKER_A
So let's implement that fairly straightforward.

[01:22:25.24 - 01:22:30.04] SPEAKER_A
If we want a multi head attention, then we want multiple heads of self attention running in parallel.

[01:22:31.08 - 01:22:35.08] SPEAKER_A
So in Pytorch we can do this by simply creating multiple heads.

[01:22:36.36 - 01:22:40.76] SPEAKER_A
So however many heads you want and then what is the head size of each?

[01:22:41.48 - 01:22:50.74] SPEAKER_A
And then we run all of them in parallel into a list and simply concatenate all of the outputs and we're concatenating over the channel dimension.

[01:22:51.70 - 01:23:00.66] SPEAKER_A
So the way this looks now is we don't have just a single attention that has a hit size of 32 because remember n embed is 32.

[01:23:01.54 - 01:23:07.86] SPEAKER_A
Instead of having one communication channel, we now have four communication channels in parallel.

[01:23:08.10 - 01:23:14.27] SPEAKER_A
And each one of these communication channels typically will be smaller correspondingly.

[01:23:14.59 - 01:23:18.59] SPEAKER_A
So because we have four communication channels, we want eight dimensional self attention.

[01:23:19.07 - 01:23:28.43] SPEAKER_A
And so from each communication channel we're going together eight dimensional vectors and then we have four of them and that concatenates to give us 32 which is the original and embed.

[01:23:28.99 - 01:23:41.55] SPEAKER_A
And so this is kind of similar to if you're familiar with convolutions, this is kind of like a group convolution because basically instead of having one large convolution, we do convolution in groups and that's multi headed self attention.

[01:23:42.51 - 01:23:46.91] SPEAKER_A
And so then here we just use essay heads, self attention heads instead.

[01:23:47.79 - 01:23:56.27] SPEAKER_A
Now I actually ran it and scrolling down I ran the same thing and then we now get this down to 2.28 roughly.

[01:23:56.75 - 01:23:58.27] SPEAKER_A
And the output is still.

[01:23:58.27 - 01:24:04.04] SPEAKER_A
The generation is still not amazing, but clearly the validation loss is improving because we were at 2.4 generations just now.

[01:24:04.76 - 01:24:10.20] SPEAKER_A
And so it helps to have multiple communication channels because obviously these tokens have a lot to talk about.

[01:24:10.68 - 01:24:12.60] SPEAKER_A
They want to find the consonants, the vowels.

[01:24:12.60 - 01:24:15.00] SPEAKER_A
They want to find the vowels just from certain positions.

[01:24:15.40 - 01:24:17.96] SPEAKER_A
They want to find any kinds of different things.

[01:24:18.28 - 01:24:25.96] SPEAKER_A
And so it helps to create multiple independent channels of communication, gather lots of different types of data and then decode the output.

[01:24:26.04 - 01:24:29.84] SPEAKER_A
Now going back to the paper for a second, of course I didn't explain this figure in full detail.

[01:24:29.84 - 01:24:33.24] SPEAKER_A
But we are starting to see some components of what we've already implemented.

[01:24:33.24 - 01:24:36.04] SPEAKER_A
We have the positional encodings, the token encodings that add.

[01:24:36.36 - 01:24:39.40] SPEAKER_A
We have the masked multi headed attention implemented.

[01:24:39.96 - 01:24:46.84] SPEAKER_A
Now here's another multi headed attention which is a cross attention to an encoder which we're not going to implement in this case.

[01:24:47.00 - 01:24:48.44] SPEAKER_A
I'm going to come back to that later.

[01:24:49.32 - 01:24:55.32] SPEAKER_A
But I want you to notice that there's a feedforward part here and then this is grouped into a block that gets repeated again and again.

[01:24:55.97 - 01:24:59.41] SPEAKER_A
Now the feedforward part here is just a simple multi layer perceptron.

[01:25:01.65 - 01:25:07.49] SPEAKER_A
So the multi headed, so here position wise FeedForward Networks is just a simple little MLP.

[01:25:08.13 - 01:25:12.61] SPEAKER_A
So I want to start basically in a similar fashion also adding computation into the network.

[01:25:13.17 - 01:25:15.57] SPEAKER_A
And this computation is on a per node level.

[01:25:16.21 - 01:25:18.49] SPEAKER_A
So I've already implemented it.

[01:25:18.49 - 01:25:22.21] SPEAKER_A
And you can see the diff highlighted on the left here when I've added or changed things.

[01:25:23.02 - 01:25:30.30] SPEAKER_A
Now before we had the multi headed self attention that did the communication, but we went way too fast to calculate the logits.

[01:25:30.78 - 01:25:36.86] SPEAKER_A
So the tokens looked at each other but didn't really have a lot of time to think on what they found from the other tokens.

[01:25:37.50 - 01:25:41.98] SPEAKER_A
And so what I've implemented here is a little feedforward single layer.

[01:25:42.22 - 01:25:47.18] SPEAKER_A
And this little layer is just a linear followed by a relu nonlinearity and that's it.

[01:25:48.15 - 01:25:58.55] SPEAKER_A
So it's just a little layer and then I call it feedforward and embed and then this feedforward is just called sequentially right after the self attention.

[01:25:58.87 - 01:26:01.43] SPEAKER_A
So we self attend, then we feed forward.

[01:26:01.75 - 01:26:06.39] SPEAKER_A
And you'll notice that the feedforward here, when it's applying linear, this is on a per token level.

[01:26:06.39 - 01:26:08.23] SPEAKER_A
All the tokens do this independently.

[01:26:08.79 - 01:26:10.95] SPEAKER_A
So the self attention is the communication.

[01:26:11.27 - 01:26:15.19] SPEAKER_A
And then once they've gathered all the data, now they need to think on that data individually.

[01:26:16.17 - 01:26:17.69] SPEAKER_A
And so that's what feedforward is doing.

[01:26:17.85 - 01:26:19.61] SPEAKER_A
And that's why I've added it here.

[01:26:20.25 - 01:26:26.89] SPEAKER_A
Now when I train this, the validation loss actually continues to go down now to 2.24 which is down from 2.28.

[01:26:27.45 - 01:26:31.21] SPEAKER_A
The outputs still look kind of terrible, but at least we've improved the situation.

[01:26:31.93 - 01:26:39.29] SPEAKER_A
And so as a preview we're going to now start to intersperse the communication with the computation.

[01:26:39.53 - 01:26:47.61] SPEAKER_A
And that's also what the transformer does when it has blocks that communicate and then compute and it groups them and replicates them.

[01:26:48.57 - 01:26:50.89] SPEAKER_A
Okay, so let me show you what we like to do.

[01:26:51.21 - 01:26:57.45] SPEAKER_A
We'd like to do something like this, we have a block and this block is basically this part here, except for the cross attention.

[01:26:58.49 - 01:27:02.17] SPEAKER_A
Now the block basically intersperses communication and the computation.

[01:27:02.49 - 01:27:10.98] SPEAKER_A
The computation, the communication is done using multi headed self attention and then the computation is done using a feed forward network on all the tokens independently.

[01:27:12.66 - 01:27:23.54] SPEAKER_A
Now what I've added here also is, you'll notice this takes the number of embeddings in the embedding dimension and number of heads that we would like, which is kind of like group size in group convolution.

[01:27:24.02 - 01:27:26.50] SPEAKER_A
And I'm saying that number of heads we'd like is 4.

[01:27:26.66 - 01:27:35.38] SPEAKER_A
And so because this is 32, we calculate that because this 32, the number of heads should be 4, the head size should be 8.

[01:27:35.71 - 01:27:37.79] SPEAKER_A
So that everything sort of works out channel wise.

[01:27:38.91 - 01:27:43.55] SPEAKER_A
So this is how the transformer structures sort of the sizes typically.

[01:27:44.19 - 01:27:45.59] SPEAKER_A
So the head size will become 8.

[01:27:45.59 - 01:27:47.47] SPEAKER_A
And then this is how we want to intersperse them.

[01:27:47.71 - 01:27:56.75] SPEAKER_A
And then here I'm trying to create blocks which is just a sequential application of block, block, block, so that we're interspersing communication feed forward many, many times.

[01:27:56.91 - 01:27:58.91] SPEAKER_A
And then finally we decode.

[01:27:59.55 - 01:28:01.39] SPEAKER_A
Now actually try to run this.

[01:28:01.80 - 01:28:06.52] SPEAKER_A
And the problem is this doesn't actually give a very good answer, very good result.

[01:28:06.68 - 01:28:10.68] SPEAKER_A
And the reason for that is we're starting to actually get like a pretty deep neural net.

[01:28:10.92 - 01:28:13.68] SPEAKER_A
And deep neural nets suffer from optimization issues.

[01:28:13.68 - 01:28:16.44] SPEAKER_A
And I think that's what we're kind of like slightly starting to run into.

[01:28:16.60 - 01:28:22.60] SPEAKER_A
So we need one more idea that we can borrow from the transformer paper to resolve those difficulties.

[01:28:22.84 - 01:28:30.12] SPEAKER_A
Now there are two optimizations that dramatically help with the depth of these networks and, and make sure that the networks remain optimizable.

[01:28:30.12 - 01:28:31.40] SPEAKER_A
Let's talk about the first one.

[01:28:31.80 - 01:28:37.56] SPEAKER_A
The first one in this diagram is you see this arrow here and then this arrow and this arrow.

[01:28:37.56 - 01:28:40.92] SPEAKER_A
Those are skip connections or sometimes called residual connections.

[01:28:41.40 - 01:28:49.24] SPEAKER_A
They come from this paper, the procedural learning for image recognition from about 2015 that introduced the concept.

[01:28:50.04 - 01:28:58.87] SPEAKER_A
Now these are basically what it means is you transform the data, but then you have a skip connection with addition from the previous features.

[01:28:59.27 - 01:29:03.67] SPEAKER_A
Now the way I like to visualize it that I prefer is the following.

[01:29:04.15 - 01:29:17.59] SPEAKER_A
Here the computation happens from the top to bottom and basically you have this residual pathway and you are free to fork off from the residual pathway, perform some computation and then project back to the residual pathway via addition.

[01:29:18.39 - 01:29:36.80] SPEAKER_A
And so you go from the, the inputs to the targets only via M. And the reason this is useful is because during backpropagation, remember from our micrograd video earlier addition distributes gradients equally to both of its branches that fed as the input.

[01:29:37.04 - 01:29:50.08] SPEAKER_A
And so the supervision or the gradients from the loss basically hop through every addition node all the way to the input and then also fork off into the residual blocks.

[01:29:51.20 - 01:29:57.76] SPEAKER_A
But basically you have this gradient superhighway that goes directly from the supervision all the way to the input unimpeded.

[01:29:58.08 - 01:30:04.40] SPEAKER_A
And then these residual blocks are usually initialized in the beginning, so they contribute very, very little if anything to the residual pathway.

[01:30:04.88 - 01:30:06.32] SPEAKER_A
They are initialized that way.

[01:30:06.72 - 01:30:15.75] SPEAKER_A
So in the beginning they are sort of almost kind of like not there, but then during the optimization they come online over time and they start to contribute.

[01:30:16.23 - 01:30:22.75] SPEAKER_A
But at least at the initialization you can go from directly supervision to the input gradient is unimpeded and just flows.

[01:30:22.75 - 01:30:25.27] SPEAKER_A
And then the blocks over time kick in.

[01:30:25.67 - 01:30:28.31] SPEAKER_A
And so that dramatically helps with the optimization.

[01:30:28.63 - 01:30:29.67] SPEAKER_A
So let's implement this.

[01:30:29.75 - 01:30:39.68] SPEAKER_A
So coming back to our block here, basically what we want to do is we want to do X equals X plus self attention and X equals X plus self feedforward.

[01:30:40.80 - 01:30:48.16] SPEAKER_A
So this is X and then we fork off and do some communication and come back and we fork off and we do some computation and come back.

[01:30:48.80 - 01:30:57.20] SPEAKER_A
So those are residual connections and then swinging back up here we also have to introduce this projection, so NN linear.

[01:30:58.56 - 01:31:00.64] SPEAKER_A
And this is going to be from.

[01:31:01.84 - 01:31:04.53] SPEAKER_A
After we concatenate this, this is the second size and embed.

[01:31:04.93 - 01:31:07.17] SPEAKER_A
So this is the output of the self tension itself.

[01:31:07.73 - 01:31:13.01] SPEAKER_A
But then we actually want to apply the projection and that's the result.

[01:31:14.29 - 01:31:17.41] SPEAKER_A
So the projection is just a linear transformation of the outcome of this layer.

[01:31:18.85 - 01:31:21.33] SPEAKER_A
So that's the projection back into the residual pathway.

[01:31:21.73 - 01:31:24.45] SPEAKER_A
And then here in the feedforward it's going to be the same thing.

[01:31:24.85 - 01:31:27.25] SPEAKER_A
I could have a self depth projection here as well.

[01:31:27.57 - 01:31:34.30] SPEAKER_A
But let me just simplify it and let me couple it inside the same sequential container.

[01:31:34.70 - 01:31:38.06] SPEAKER_A
And so this is the projection layer going back into the residual pathway.

[01:31:39.26 - 01:31:41.66] SPEAKER_A
And so that's.

[01:31:41.66 - 01:31:42.54] SPEAKER_A
Well that's it.

[01:31:42.62 - 01:31:43.70] SPEAKER_A
So now we can train this.

[01:31:43.70 - 01:31:45.42] SPEAKER_A
So I implemented one more small change.

[01:31:45.82 - 01:31:52.46] SPEAKER_A
When you look into the paper again you see that the dimensionality of input and output is 512 for them.

[01:31:52.46 - 01:31:58.62] SPEAKER_A
And they're saying that the inner layer here in the feed forward has dimensionality of 2448, so there's a multiplier of 4.

[01:31:59.26 - 01:32:05.02] SPEAKER_A
And so the inner layer of the feedforward network should be multiplied by four in terms of channel sizes.

[01:32:05.10 - 01:32:15.10] SPEAKER_A
So I came here and I multiplied four times, embed here for the Feed forward and then from 4 times n embed coming back down to N embed when we go back to the project to the projection.

[01:32:15.34 - 01:32:22.06] SPEAKER_A
So adding a bit of computation here and growing that layer that is in the residual block on the side of the residual pathway.

[01:32:23.12 - 01:32:27.92] SPEAKER_A
And then I train this and we actually get down all the way to 2.08 validation loss.

[01:32:28.08 - 01:32:33.00] SPEAKER_A
And we also see that the network is starting to get big enough that our train loss is getting ahead of validation loss.

[01:32:33.00 - 01:32:35.28] SPEAKER_A
So we're starting to see like a little bit of overfitting.

[01:32:36.16 - 01:32:44.24] SPEAKER_A
And our generations here are still not amazing, but at least you see that we can see like is here this.

[01:32:44.24 - 01:32:48.56] SPEAKER_A
Now grievesync like this starts to almost look like English.

[01:32:49.20 - 01:32:51.28] SPEAKER_A
So yeah, we're starting to really get there.

[01:32:51.52 - 01:32:56.40] SPEAKER_A
Okay, and the second innovation that is very helpful for optimizing very deep neural networks is right here.

[01:32:56.80 - 01:32:59.12] SPEAKER_A
So we have this addition now that's the residual part.

[01:32:59.20 - 01:33:01.92] SPEAKER_A
But this norm is referring to something called layer norm.

[01:33:02.56 - 01:33:07.28] SPEAKER_A
So layer norm is implemented in Pytorch, it's a paper that came out a while back here.

[01:33:10.00 - 01:33:12.48] SPEAKER_A
And layer norm is very, very similar to bash norm.

[01:33:12.72 - 01:33:17.69] SPEAKER_A
So remember back to our make more Series Part 3, we implemented batch normalization.

[01:33:18.57 - 01:33:29.93] SPEAKER_A
And batch normalization basically just made sure that across the batch dimension, any individual neuron had unit Gaussian distribution.

[01:33:30.25 - 01:33:35.05] SPEAKER_A
So it was zero mean and unit standard deviation one standard deviation output.

[01:33:35.93 - 01:33:40.17] SPEAKER_A
So what I did here is I'm copy pasting the bash term 1D that we developed in our make more series.

[01:33:41.10 - 01:33:49.66] SPEAKER_A
And see here we can initialize for example this module and we can have a batch of 32100 dimensional vectors feeding through the batch norm layer.

[01:33:50.22 - 01:33:59.34] SPEAKER_A
So what this does is it guarantees that when we look at just the 0 mean 1 standard deviation.

[01:33:59.82 - 01:34:03.18] SPEAKER_A
So it's normalizing every single column of this input.

[01:34:03.90 - 01:34:09.24] SPEAKER_A
Now the rows are not going to be normalized by default because we're just normalizing columns.

[01:34:09.72 - 01:34:11.32] SPEAKER_A
So let's now implement layer norm.

[01:34:11.88 - 01:34:13.08] SPEAKER_A
It's very complicated.

[01:34:13.24 - 01:34:17.24] SPEAKER_A
Look, we come here, we Change this from 0 to 1.

[01:34:17.80 - 01:34:21.16] SPEAKER_A
So we don't normalize the columns, we normalize the rows.

[01:34:21.80 - 01:34:23.96] SPEAKER_A
And now we've implemented layer norm.

[01:34:25.24 - 01:34:32.24] SPEAKER_A
So now the columns are not going to be normalized, but the rows are going to be normalized.

[01:34:32.24 - 01:34:36.77] SPEAKER_A
For every individual example, it 100 dimensional vector is normalized in this way.

[01:34:37.17 - 01:34:52.21] SPEAKER_A
And because our computation now does not span across examples, we can delete all of this buffers stuff because we can always apply this operation and don't need to maintain any running buffers so we don't need the buffers.

[01:34:53.41 - 01:34:54.29] SPEAKER_A
We don't.

[01:34:55.17 - 01:34:57.49] SPEAKER_A
There's no distinction between training and test time.

[01:34:59.41 - 01:35:01.43] SPEAKER_A
And we don't need these running buffers.

[01:35:01.67 - 01:35:03.51] SPEAKER_A
We do keep gamma and beta.

[01:35:03.59 - 01:35:04.87] SPEAKER_A
We don't need the momentum.

[01:35:04.87 - 01:35:06.55] SPEAKER_A
We don't care if it's training or not.

[01:35:07.27 - 01:35:13.75] SPEAKER_A
And this is now a layer norm and it normalizes the rows instead of the columns.

[01:35:13.99 - 01:35:18.39] SPEAKER_A
And this here is identical to basically this here.

[01:35:19.51 - 01:35:22.31] SPEAKER_A
So let's now implement layer norm in our transformer.

[01:35:22.39 - 01:35:29.04] SPEAKER_A
Before I incorporate the layer norm, I just wanted to note that as I said, very few details about the transformer have changed in the last five years.

[01:35:29.04 - 01:35:32.08] SPEAKER_A
But this is actually something that slightly departs from the original paper.

[01:35:32.48 - 01:35:44.40] SPEAKER_A
You see that the add and norm is applied after the transformation, but now it is a bit more basically common to apply the layer norm before the transformation.

[01:35:44.40 - 01:35:46.32] SPEAKER_A
So there's a reshuffling of the layer norms.

[01:35:46.96 - 01:35:50.68] SPEAKER_A
So this is called the pre norm formulation and that's the one that we're going to implement as well.

[01:35:50.68 - 01:35:52.62] SPEAKER_A
So slight deviation from the original original paper.

[01:35:53.18 - 01:35:54.86] SPEAKER_A
Basically we need two layer norms.

[01:35:54.86 - 01:36:01.98] SPEAKER_A
Layer norm one is NN layer norm and we tell it how many what is the embedding dimension?

[01:36:02.62 - 01:36:04.54] SPEAKER_A
And we need the second layer norm.

[01:36:05.18 - 01:36:08.62] SPEAKER_A
And then here the layer norms are applied immediately on X.

[01:36:09.34 - 01:36:17.44] SPEAKER_A
So self layer norm 1 applied on x and self layer norm 2 applied on x before it goes into self attention and feed forward.

[01:36:19.11 - 01:36:21.79] SPEAKER_A
And the size of the layer norm here is an embed.

[01:36:21.79 - 01:36:22.55] SPEAKER_A
So 32.

[01:36:23.11 - 01:36:30.87] SPEAKER_A
So when the layer norm is normalizing our features, it is the normalization here happens.

[01:36:31.35 - 01:36:33.91] SPEAKER_A
The mean and the variance are taken over 32 numbers.

[01:36:34.15 - 01:36:37.83] SPEAKER_A
So the batch and the time act as batch dimensions, both of them.

[01:36:38.31 - 01:36:48.46] SPEAKER_A
So this is kind of like a per token transformation that just normalizes the features and makes them unit mean, unit Gaussian at initialization.

[01:36:49.26 - 01:37:02.62] SPEAKER_A
But of course, because these layer norms inside it have these gamma and beta trainable parameters, the layer norm will eventually create outputs that might not be unit Gaussian, but the optimization will determine that.

[01:37:03.42 - 01:37:07.90] SPEAKER_A
So for now this is incorporating the layer norms and let's train them up.

[01:37:08.30 - 01:37:14.02] SPEAKER_A
Okay, so I let it run and we see that we get down to 2.06, which is better than the previous 2.08.

[01:37:14.18 - 01:37:20.42] SPEAKER_A
So a slight improvement by adding the layer norms and I expect that they help even more if we had bigger and deeper network.

[01:37:20.98 - 01:37:24.42] SPEAKER_A
One more thing I forgot to add is that there should be a layer norm here.

[01:37:24.42 - 01:37:32.34] SPEAKER_A
Also typically at the end of the transformer and right before the final linear layer that decodes into vocabulary.

[01:37:32.66 - 01:37:34.10] SPEAKER_A
So I added that as well.

[01:37:34.74 - 01:37:38.95] SPEAKER_A
So at this stage we actually have a pretty complete transformer according to the original paper.

[01:37:39.11 - 01:37:41.03] SPEAKER_A
And it's a decoder only transformer.

[01:37:41.35 - 01:37:42.71] SPEAKER_A
I'll talk about that in a second.

[01:37:43.27 - 01:37:48.71] SPEAKER_A
But at this stage the major pieces are in place, so we can try to scale this up and see how well we can push this number.

[01:37:49.35 - 01:37:54.39] SPEAKER_A
Now, in order to scale up the model, I had to perform some cosmetic changes here to make it nicer.

[01:37:54.55 - 01:38:00.63] SPEAKER_A
So I introduced this variable called N layer, which just specifies how many layers of the blocks we're going to have.

[01:38:01.03 - 01:38:04.58] SPEAKER_A
I create a bunch of blocks and we have a new variable number of heads as well.

[01:38:05.30 - 01:38:08.58] SPEAKER_A
I pulled out the layer norm here and so this is identical.

[01:38:09.06 - 01:38:12.66] SPEAKER_A
Now one thing that I did briefly change is I added dropout.

[01:38:13.22 - 01:38:21.14] SPEAKER_A
So dropout is something that you can add right before the residual connection back or right before the connection back into the residual pathway.

[01:38:21.62 - 01:38:24.18] SPEAKER_A
So we can drop out that as the last layer here.

[01:38:24.66 - 01:38:28.82] SPEAKER_A
We can drop out here at the end of the multi headed extension as well.

[01:38:29.30 - 01:38:35.31] SPEAKER_A
And, and we can also dropout here when we calculate the basically affinities.

[01:38:35.31 - 01:38:41.31] SPEAKER_A
And after the softmax we can drop out some of those so we can randomly prevent some of the nodes from communicating.

[01:38:42.03 - 01:38:46.99] SPEAKER_A
And so dropout comes from this paper from 2014 or so.

[01:38:47.55 - 01:39:01.74] SPEAKER_A
And basically it takes your neural net and it randomly, every forward backward pass shuts off some subset of neurons, so randomly drops them to zero and trains without them.

[01:39:02.14 - 01:39:08.30] SPEAKER_A
And what this does effectively is because the mask of what's being dropped out has changed every single forward backward pass.

[01:39:08.46 - 01:39:12.70] SPEAKER_A
It ends up kind of training an ensemble of sub networks.

[01:39:13.02 - 01:39:20.46] SPEAKER_A
And then at test time everything is fully enabled and kind of all of those subnetworks are merged into a single ensemble, if you can, if you want to think about it that way.

[01:39:20.86 - 01:39:23.06] SPEAKER_A
So I would read the paper to get the full, full detail.

[01:39:23.30 - 01:39:27.38] SPEAKER_A
For now we're just going to stay on the level of this is a regularization technique.

[01:39:27.62 - 01:39:32.18] SPEAKER_A
And I added it because I'm about to scale up the model quite a bit and I was concerned about overfitting.

[01:39:33.46 - 01:39:39.38] SPEAKER_A
So now when we scroll up to the top, we'll see that I changed a number of hyperparameters here about our neural net.

[01:39:39.78 - 01:39:41.54] SPEAKER_A
So I made the batch size be much larger.

[01:39:41.54 - 01:39:45.14] SPEAKER_A
Now 64, I changed the block size to be 256.

[01:39:45.46 - 01:39:48.10] SPEAKER_A
So previously it was just 8, 8 characters of context.

[01:39:48.44 - 01:39:50.88] SPEAKER_A
Now it is 256 characters of context.

[01:39:50.88 - 01:39:52.84] SPEAKER_A
To predict the 257th.

[01:39:54.20 - 01:39:59.48] SPEAKER_A
I brought down the learning rate a little bit because the neural net is now much bigger So I brought down the learning rate.

[01:40:00.04 - 01:40:03.56] SPEAKER_A
The embedding dimension is now 384 and there are six heads.

[01:40:03.88 - 01:40:10.28] SPEAKER_A
So 384 divided six means that every head is 64 dimensional as a standard.

[01:40:11.00 - 01:40:15.49] SPEAKER_A
And then there are going to be six layers of that and the dropout will be at 0.2.

[01:40:15.49 - 01:40:23.01] SPEAKER_A
So every forward, backward pass, 20% of all of these intermediate calculations are disabled and dropped to zero.

[01:40:23.97 - 01:40:26.13] SPEAKER_A
And then I already trained this and I ran it.

[01:40:26.29 - 01:40:27.77] SPEAKER_A
So Drumroll.

[01:40:27.77 - 01:40:28.61] SPEAKER_A
How well does it perform?

[01:40:29.57 - 01:40:30.77] SPEAKER_A
So let me just scroll up here.

[01:40:32.53 - 01:40:40.05] SPEAKER_A
We get a validation loss of 1.48, which is actually quite a bit of an improvement on what we had before, which I think was 2.07.

[01:40:40.48 - 01:40:45.76] SPEAKER_A
So we went from 2.07 all the way down to 1.48 just by scaling up this neural net with the code that we have.

[01:40:46.24 - 01:40:48.08] SPEAKER_A
And this of course ran for a lot longer.

[01:40:48.08 - 01:40:52.80] SPEAKER_A
This maybe trained for I want to say about 15 minutes on my A100 GPU.

[01:40:52.80 - 01:40:54.00] SPEAKER_A
So that's a pretty good GPU.

[01:40:54.40 - 01:40:58.52] SPEAKER_A
And if you don't have a GPU, you're not going to be able to reproduce this on a cpu.

[01:40:58.52 - 01:41:02.72] SPEAKER_A
This would be, I would not run this on a CPU or a MacBook or something like that.

[01:41:02.72 - 01:41:07.29] SPEAKER_A
You'll have to break down the number of layers and, and the embedding dimension and so on.

[01:41:08.33 - 01:41:10.73] SPEAKER_A
But in about 15 minutes we can get this kind of a result.

[01:41:11.13 - 01:41:19.85] SPEAKER_A
And I'm printing some of the Shakespeare here, but what I did also is I printed 10,000 characters, so a lot more and I wrote them to a file.

[01:41:20.49 - 01:41:28.01] SPEAKER_A
And so here we see some of the outputs, so it's a lot more recognizable as the input text file.

[01:41:28.17 - 01:41:30.73] SPEAKER_A
So the input text file, just for reference, looked like this.

[01:41:31.94 - 01:41:34.26] SPEAKER_A
So there's always like someone speaking in this manner.

[01:41:34.66 - 01:41:42.42] SPEAKER_A
And our predictions now take on that form, except of course they're nonsensical when you actually read them.

[01:41:43.06 - 01:41:53.30] SPEAKER_A
So it is every crimty be a house oh those prepaition we give heed, you know.

[01:41:56.10 - 01:41:58.18] SPEAKER_A
Oho sent me, you mighty lord.

[01:42:00.85 - 01:42:02.21] SPEAKER_A
Anyway, so you can read through this.

[01:42:02.69 - 01:42:10.21] SPEAKER_A
It's nonsensical of course, but this is just a transformer trained on the character level for 1 million characters that come from Shakespeare.

[01:42:10.21 - 01:42:13.77] SPEAKER_A
So it's sort of like blabbers on in Shakespeare like manner.

[01:42:13.77 - 01:42:16.13] SPEAKER_A
But it doesn't of course make sense at this scale.

[01:42:17.01 - 01:42:20.37] SPEAKER_A
But I think still a pretty good demonstration of what's possible.

[01:42:21.89 - 01:42:28.30] SPEAKER_A
So now I think that kind of like concludes the programming section of this video.

[01:42:28.46 - 01:42:37.10] SPEAKER_A
We basically kind of did a pretty good job of implementing this transformer, but the picture doesn't exactly match up to what we've done.

[01:42:37.34 - 01:42:39.58] SPEAKER_A
So what's going on with all these additional parts here?

[01:42:39.98 - 01:42:43.42] SPEAKER_A
So let me finish explaining this architecture and why it looks so funky.

[01:42:44.06 - 01:42:49.02] SPEAKER_A
Basically what's happening here is what we implemented here is a decoder only transformer.

[01:42:49.34 - 01:42:51.10] SPEAKER_A
So there's no component here.

[01:42:51.10 - 01:42:55.30] SPEAKER_A
This part is called the encoder and there's no cross attention block here.

[01:42:55.70 - 01:42:58.90] SPEAKER_A
Our block only has a self attention and the feed forward.

[01:42:58.98 - 01:43:02.58] SPEAKER_A
So it is missing this third in between piece here.

[01:43:02.82 - 01:43:04.26] SPEAKER_A
This piece does cross attention.

[01:43:04.58 - 01:43:08.02] SPEAKER_A
So we don't have it and we don't have the encoder, we just have the decoder.

[01:43:08.10 - 01:43:14.82] SPEAKER_A
And the reason we have a decoder only is because we are just generating text and it's unconditioned on anything.

[01:43:15.14 - 01:43:17.67] SPEAKER_A
We're just blabbering on according to a given data set.

[01:43:18.31 - 01:43:23.67] SPEAKER_A
What makes it a decoder is that we are using the triangular mask in our transformer.

[01:43:23.75 - 01:43:27.83] SPEAKER_A
So it has this autoregressive property where we can just go and sample from it.

[01:43:28.63 - 01:43:36.15] SPEAKER_A
So the fact that it's using the triangular mask to mask out the attention makes it a decoder and it can be used for language modeling.

[01:43:36.79 - 01:43:42.49] SPEAKER_A
Now, the reason that the original paper had an encoder decoder architecture is because it is a machine translation paper.

[01:43:43.36 - 01:43:45.44] SPEAKER_A
So it is concerned with a different setting.

[01:43:45.52 - 01:43:55.28] SPEAKER_A
In particular, it expects some tokens that encode, say for example, French, and then it is expected to decode the translation in English.

[01:43:56.40 - 01:43:59.04] SPEAKER_A
So typically these here are special tokens.

[01:43:59.52 - 01:44:02.88] SPEAKER_A
So you are expected to read in this and condition on it.

[01:44:03.20 - 01:44:06.32] SPEAKER_A
And then you start off the generation with a special token called start.

[01:44:06.72 - 01:44:11.96] SPEAKER_A
So this is a special new token that you introduce and always place in the beginning.

[01:44:12.36 - 01:44:14.84] SPEAKER_A
And then the network is expected to output.

[01:44:15.16 - 01:44:17.12] SPEAKER_A
Neural networks are awesome.

[01:44:17.12 - 01:44:19.72] SPEAKER_A
And then a special end token to finish the generation.

[01:44:21.24 - 01:44:25.52] SPEAKER_A
So this part here will be decoded exactly as we've done it.

[01:44:25.52 - 01:44:28.36] SPEAKER_A
Neural networks are awesome, will be identical to what we did.

[01:44:28.92 - 01:44:35.23] SPEAKER_A
But unlike what we did, they want to condition the generation on some additional information.

[01:44:35.47 - 01:44:39.79] SPEAKER_A
And in that case, this additional information is the French sentence that they should be translating.

[01:44:40.67 - 01:44:44.03] SPEAKER_A
So what they do now is they bring in the encoder.

[01:44:44.43 - 01:44:47.31] SPEAKER_A
Now the encoder reads this part here.

[01:44:47.79 - 01:44:54.11] SPEAKER_A
So we're only going to take the part of French and we're going to create tokens from it exactly as we've seen in our video.

[01:44:54.51 - 01:44:59.39] SPEAKER_A
And we're going to put a transformer on it, but there's going to be no triangular mask.

[01:44:59.39 - 01:45:02.43] SPEAKER_A
And so all the tokens are allowed to talk to each other as much as they want.

[01:45:02.85 - 01:45:07.49] SPEAKER_A
And they're just encoding whatever's the content of this French sentence.

[01:45:08.21 - 01:45:12.77] SPEAKER_A
Once they've encoded it, they basically come out in the top here.

[01:45:13.25 - 01:45:26.45] SPEAKER_A
And then what happens here is in our decoder which does the language modeling, there's an additional connection here to the outputs of the encoder and that is brought in through cross attention.

[01:45:27.09 - 01:45:38.56] SPEAKER_A
So the queries are still generated from X, but now the keys and the values are coming from the side, the keys and the values are coming from the top, generated by the nodes that came outside of the encoder.

[01:45:39.12 - 01:45:47.12] SPEAKER_A
And those tops the keys and the values there, the top of it feed in on the side into every single block of the decoder.

[01:45:47.36 - 01:45:49.76] SPEAKER_A
And so that's why there's an additional cross attention.

[01:45:50.16 - 01:46:04.35] SPEAKER_A
And really what it's doing is it's conditioning the decoding not just on the past of this current decoding, but also on having seen the fully encoded French prompt, sort of.

[01:46:04.91 - 01:46:10.19] SPEAKER_A
And so it's an encoder decoder model, which is why we have those two transformers, an additional block and so on.

[01:46:10.43 - 01:46:13.47] SPEAKER_A
So we did not do this because we have nothing to encode.

[01:46:13.47 - 01:46:14.39] SPEAKER_A
There's no conditioning.

[01:46:14.39 - 01:46:16.71] SPEAKER_A
We just have a text file and we just want to imitate it.

[01:46:16.71 - 01:46:19.71] SPEAKER_A
And that's why we are using a decoder only transformer.

[01:46:19.87 - 01:46:21.55] SPEAKER_A
Exactly as done in GPT.

[01:46:22.89 - 01:46:27.45] SPEAKER_A
Okay, so now I wanted to do a very brief walkthrough of Nano GPT, which you can find on my GitHub.

[01:46:27.93 - 01:46:30.81] SPEAKER_A
And Nano GPT is basically two files of interest.

[01:46:31.05 - 01:46:33.37] SPEAKER_A
There's Train Py and Model Py.

[01:46:33.69 - 01:46:36.73] SPEAKER_A
Train Py is all the boilerplate code for training the network.

[01:46:36.89 - 01:46:40.01] SPEAKER_A
It is basically all the stuff that we had here.

[01:46:40.01 - 01:46:41.13] SPEAKER_A
It's the training loop.

[01:46:41.77 - 01:46:53.37] SPEAKER_A
It's just that it's a lot more complicated because we're saving and loading checkpoints and pre trained weights and we are decaying the learning rate and compiling the model and using distributed training across multiple nodes or GPUs.

[01:46:53.69 - 01:46:59.05] SPEAKER_A
So the training Py gets a little bit more hairy, complicated, there's more options, etc.

[01:46:59.53 - 01:47:04.01] SPEAKER_A
But the model Py should look very, very similar to what we've done here.

[01:47:04.17 - 01:47:06.41] SPEAKER_A
In fact, the model is almost identical.

[01:47:07.45 - 01:47:10.73] SPEAKER_A
So first here we have the causal self attention block.

[01:47:10.97 - 01:47:13.45] SPEAKER_A
And all of this should look very, very recognizable to you.

[01:47:13.69 - 01:47:20.97] SPEAKER_A
We're producing queries, keys, values, we're doing dot products, we're masking, applying softmax, optionally dropping out.

[01:47:21.45 - 01:47:23.69] SPEAKER_A
And here we are pooling the values.

[01:47:24.25 - 01:47:32.97] SPEAKER_A
What is different here is that in our code I have separated out the multi headed attention into just a single individual head.

[01:47:33.53 - 01:47:37.13] SPEAKER_A
And then here I have multiple heads and I explicitly concatenate them.

[01:47:37.77 - 01:47:43.38] SPEAKER_A
Whereas here all of it is implemented in a batched manner inside a single causal self attention.

[01:47:43.78 - 01:47:49.22] SPEAKER_A
And so we don't just have a B and a T and a C dimension, we also end up with a fourth dimension which is the heads.

[01:47:49.86 - 01:47:58.02] SPEAKER_A
And so it just gets a lot more sort of hairy because we have four dimensional array tensors now, but it is equivalent mathematically.

[01:47:58.42 - 01:48:00.50] SPEAKER_A
So the exact same thing is happening as what we have.

[01:48:00.74 - 01:48:05.30] SPEAKER_A
It's just, it's a bit more efficient because all the heads are now treated as a batch dimension as well.

[01:48:06.75 - 01:48:13.07] SPEAKER_A
Then we have the multilayer perceptron, it's using the GALU nonlinearity which is defined here instead of relu.

[01:48:13.23 - 01:48:15.15] SPEAKER_A
And this is done just because OpenAI used it.

[01:48:15.15 - 01:48:16.91] SPEAKER_A
And I want to be able to load their checkpoints.

[01:48:18.27 - 01:48:22.67] SPEAKER_A
The blocks of the transformer are identical, the communicate and the compute phase as we saw.

[01:48:23.15 - 01:48:24.79] SPEAKER_A
And then the GPT will be identical.

[01:48:24.79 - 01:48:31.55] SPEAKER_A
We have the position encodings, token encodings, the blocks, the layer norm at the end, the final linear layer.

[01:48:32.48 - 01:48:34.40] SPEAKER_A
And this should look all very recognizable.

[01:48:34.96 - 01:48:38.16] SPEAKER_A
And there's a bit more here because I'm loading checkpoints and stuff like that.

[01:48:38.56 - 01:48:42.72] SPEAKER_A
I'm separating out the parameters into those that should be weight decayed and those that shouldn't.

[01:48:44.00 - 01:48:46.24] SPEAKER_A
But the generate function should also be very, very similar.

[01:48:46.80 - 01:48:53.68] SPEAKER_A
So a few details are different, but you should definitely be able to look at this file and be able to understand a lot of the pieces now.

[01:48:54.08 - 01:48:56.00] SPEAKER_A
So let's now bring things back to ChatGPT.

[01:48:56.72 - 01:49:01.52] SPEAKER_A
What would it look like if we wanted to train ChatGPT ourselves and how does it relate to what we learned today?

[01:49:02.56 - 01:49:04.80] SPEAKER_A
Well, to train in ChatGPT there are roughly two stages.

[01:49:05.12 - 01:49:08.56] SPEAKER_A
First is the pre training stage and then the fine tuning stage.

[01:49:08.96 - 01:49:18.32] SPEAKER_A
In the pre training stage we are training on a large chunk of Internet and just trying to get a first decoder only transformer to babble text.

[01:49:18.72 - 01:49:25.60] SPEAKER_A
So it's very, very similar to what we've done ourselves, except we've done like a tiny little baby pre training step.

[01:49:26.80 - 01:49:31.39] SPEAKER_A
And so in our case this is how you print a number of parameters.

[01:49:31.55 - 01:49:33.31] SPEAKER_A
I printed it and it's about 10 million.

[01:49:33.63 - 01:49:41.31] SPEAKER_A
So this transformer that I created here to create little Shakespeare Transformer was about 10 million parameters.

[01:49:41.63 - 01:49:46.59] SPEAKER_A
Our data set is roughly 1 million characters, so roughly 1 million tokens.

[01:49:46.83 - 01:49:49.55] SPEAKER_A
But you have to remember that OpenAI uses different vocabulary.

[01:49:49.55 - 01:49:54.19] SPEAKER_A
They're not on the character level, they use these subword Chunks of words.

[01:49:54.58 - 01:49:57.62] SPEAKER_A
And so they have a vocabulary of 50,000 roughly elements.

[01:49:57.86 - 01:50:00.50] SPEAKER_A
And so their sequences are a bit more condensed.

[01:50:01.30 - 01:50:08.34] SPEAKER_A
So our data set, the Shakespeare dataset would be probably around 300,000 tokens in the OpenAI vocabulary roughly.

[01:50:09.46 - 01:50:13.94] SPEAKER_A
So we trained about 10 million parameter model on roughly 300,000 tokens.

[01:50:14.18 - 01:50:23.98] SPEAKER_A
Now when you go to the GPT3 paper and you look at the transformers that they trained, they trained a number of transformers of different sizes.

[01:50:24.38 - 01:50:28.06] SPEAKER_A
But the biggest transformer here has 175 billion parameters.

[01:50:28.46 - 01:50:29.98] SPEAKER_A
So ours is again 10 million.

[01:50:30.70 - 01:50:33.14] SPEAKER_A
They used this number of layers in the transformer.

[01:50:33.14 - 01:50:40.78] SPEAKER_A
This is the N embed, this is the number of heads and this is the head size and then this is the batch size.

[01:50:41.26 - 01:50:45.58] SPEAKER_A
So ours was 65 and learning rate is similar.

[01:50:45.98 - 01:50:50.08] SPEAKER_A
Now when they train the this transformer, they trained on 300 billion tokens.

[01:50:50.64 - 01:50:56.40] SPEAKER_A
So again, remember, ours is about 300,000, so this is about a million fold increase.

[01:50:56.72 - 01:50:59.28] SPEAKER_A
And this number would not be even that large by today's standards.

[01:50:59.28 - 01:51:01.92] SPEAKER_A
You'd be going up 1 trillion and above.

[01:51:02.72 - 01:51:09.68] SPEAKER_A
So they are training a significantly larger model on a good chunk of the Internet.

[01:51:09.84 - 01:51:11.52] SPEAKER_A
And that is the pre training stage.

[01:51:11.76 - 01:51:14.96] SPEAKER_A
But otherwise these hyperparameters should be fairly recognizable to you.

[01:51:15.19 - 01:51:18.95] SPEAKER_A
And the architecture is actually like nearly identical to what we implemented ourselves.

[01:51:19.27 - 01:51:22.35] SPEAKER_A
But of course it's a massive infrastructure challenge to train.

[01:51:22.35 - 01:51:29.51] SPEAKER_A
This you're talking about typically thousands of GPUs having to talk to each other to train models of this size.

[01:51:29.75 - 01:51:31.35] SPEAKER_A
So that's just the pre training stage.

[01:51:31.75 - 01:51:39.99] SPEAKER_A
Now after you complete the pre training stage, you don't get something that responds to your questions with answers and is not helpful and etc.

[01:51:39.99 - 01:51:42.91] SPEAKER_A
You get a document completer, right?

[01:51:42.91 - 01:51:46.91] SPEAKER_A
So it babbles, but it doesn't babble Shakespeare, it babbles Internet.

[01:51:46.91 - 01:51:52.23] SPEAKER_A
It will create arbitrary news articles and documents and it will try to complete documents because that's what it's trained for.

[01:51:52.23 - 01:51:53.71] SPEAKER_A
It's trying to complete the sequence.

[01:51:54.11 - 01:51:58.79] SPEAKER_A
So when you give it a question, it would just potentially just give you more questions.

[01:51:58.79 - 01:52:00.19] SPEAKER_A
It would follow with more questions.

[01:52:00.27 - 01:52:06.43] SPEAKER_A
It will do whatever it looks like some closed document would do in the training data on the Internet.

[01:52:06.69 - 01:52:09.01] SPEAKER_A
And so who knows, you're getting kind of like undefined behavior.

[01:52:09.01 - 01:52:12.85] SPEAKER_A
It might basically answer to questions with other questions.

[01:52:12.93 - 01:52:16.45] SPEAKER_A
It might ignore your question, it might just try to complete some news article.

[01:52:16.77 - 01:52:19.17] SPEAKER_A
It's totally undermined, as we say.

[01:52:19.81 - 01:52:23.81] SPEAKER_A
So the second fine tuning stage is to actually align it to be an assistant.

[01:52:24.29 - 01:52:26.13] SPEAKER_A
And this is the second stage.

[01:52:26.85 - 01:52:31.65] SPEAKER_A
And so this ChatGPT blog post from OpenAI talks a little bit about how this stage is achieved.

[01:52:32.46 - 01:52:37.42] SPEAKER_A
We basically there's roughly three steps to this stage.

[01:52:37.98 - 01:52:43.82] SPEAKER_A
So what they do here is they start to collect training data that looks specifically like what an assistant would do.

[01:52:43.98 - 01:52:48.22] SPEAKER_A
So they have documents that have the format where the question is on top and then an answer is below.

[01:52:48.46 - 01:52:52.70] SPEAKER_A
And they have a large number of these, but probably not on the order of the Internet.

[01:52:52.94 - 01:52:56.30] SPEAKER_A
This is probably on the order of maybe thousands of examples.

[01:52:56.94 - 01:53:04.18] SPEAKER_A
And so they then fine tune the model to basically only focus on documents that look like that.

[01:53:04.42 - 01:53:06.26] SPEAKER_A
And so you're starting to slowly align it.

[01:53:06.26 - 01:53:10.26] SPEAKER_A
So it's going to expect a question at the top and it's going to expect to complete the answer.

[01:53:10.82 - 01:53:15.78] SPEAKER_A
And these very, very large models are very sample efficient during their fine tuning.

[01:53:15.86 - 01:53:17.30] SPEAKER_A
So this actually somewhat works.

[01:53:17.70 - 01:53:20.02] SPEAKER_A
But that's just step one, that's just fine tuning.

[01:53:20.26 - 01:53:31.52] SPEAKER_A
So then they actually have more steps where, okay, the second step is you let the model respond and then different raters look at the different responses and rank them for their preference as to which one is better than the other.

[01:53:31.84 - 01:53:42.32] SPEAKER_A
They use that to train a reward model so they can predict basically using a different network, how much of any candidate response would be desirable.

[01:53:42.80 - 01:54:03.05] SPEAKER_A
And then once they have a reward model they run ppo, which is a form of policy gradient reinforcement learning optimizer to to fine tune this sampling policy so that the answers that ChatGPT now generates are expected to score a high reward according to the reward model.

[01:54:03.53 - 01:54:07.57] SPEAKER_A
And so basically there's a whole aligning stage here or fine tuning stage.

[01:54:07.57 - 01:54:09.93] SPEAKER_A
It's got multiple steps in between there as well.

[01:54:10.25 - 01:54:16.01] SPEAKER_A
And it takes the model from being a document completer to a question answerer.

[01:54:16.50 - 01:54:17.94] SPEAKER_A
And that's like a whole separate stage.

[01:54:18.34 - 01:54:20.70] SPEAKER_A
A lot of this data is not available publicly.

[01:54:20.70 - 01:54:25.30] SPEAKER_A
It is internal to OpenAI and it's much harder to replicate this stage.

[01:54:26.66 - 01:54:29.06] SPEAKER_A
And so that's roughly what would give you a chatgpt.

[01:54:29.54 - 01:54:32.26] SPEAKER_A
And Nano GPT focuses on the pre training stage.

[01:54:32.34 - 01:54:34.34] SPEAKER_A
Okay, and that's everything that I wanted to cover today.

[01:54:35.14 - 01:54:43.86] SPEAKER_A
So we trained to summarize a decoder only transformer following this famous paper Attention Is all youl need from 2017.

[01:54:45.00 - 01:54:46.60] SPEAKER_A
And so that's basically a GPT.

[01:54:47.08 - 01:54:51.40] SPEAKER_A
We trained it on a tiny Shakespeare and got sensible results.

[01:54:52.68 - 01:54:56.76] SPEAKER_A
All of the training code is roughly 200 lines of code.

[01:54:57.08 - 01:55:00.20] SPEAKER_A
I will be releasing this code base.

[01:55:00.52 - 01:55:05.56] SPEAKER_A
So also it comes with all the git log commits along the way as we built it up.

[01:55:06.68 - 01:55:10.59] SPEAKER_A
In addition to this code, I'm going to release the notebook.

[01:55:10.59 - 01:55:25.79] SPEAKER_A
Of course the Google Collab and I hope that gave you a sense for how you can train these models like say GPT3 that will be architecturally basically identical to what we have, but they are somewhere between 10,000 and 1 million times bigger, depending on how you count.

[01:55:26.75 - 01:55:29.71] SPEAKER_A
And so that's all I have for now.

[01:55:30.11 - 01:55:34.19] SPEAKER_A
We did not talk about any of the fine tuning stages that would typically go on top of this.

[01:55:34.51 - 01:55:53.16] SPEAKER_A
So if you're interested in something that's not just language modeling but, but you actually want to, say, perform tasks or you want them to be aligned in a specific way or you want to detect sentiment or anything like that, basically anytime you don't want something that's just a document completer, you have to complete further stages of fine tuning, which we did not cover.

[01:55:54.12 - 01:56:04.92] SPEAKER_A
And that could be simple, supervised fine tuning, or it can be something more fancy like we see in ChatGPT, where you actually train a reward model and then do runs of PPO to align it with respect to the reward model.

[01:56:05.24 - 01:56:07.24] SPEAKER_A
So there's a lot more that can be done on top of it.

[01:56:07.32 - 01:56:13.08] SPEAKER_A
I think for now we're starting to get to about 2 hours mark, so I'm going to kind of finish here.

[01:56:14.28 - 01:56:18.20] SPEAKER_A
I hope you enjoyed the lecture and yeah, go forth and transform.

[01:56:18.36 - 01:56:19.08] SPEAKER_A
See you later.

---

*Сделано в [Whisper AI](https://t.me/WhisperSummaryAI_bot)*
