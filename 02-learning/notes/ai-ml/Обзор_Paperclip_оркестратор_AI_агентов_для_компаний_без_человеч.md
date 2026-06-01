# Обзор Paperclip: оркестратор AI‑агентов для компаний без человеческого участия

Полная версия. Дата создания: ⁨03.05.2026⁩

---

[00:00.12 - 00:44.19] (SPEAKER_3) How do you turn a group of AI agents into a company that actually runs itself? You know, with org charts, roles, goals, budgets, and agents working around the clock 24 seven. There's this project called Paperclip. Maybe you've seen it because it just blew up. It got 30,000 GitHub stars in the last three weeks. And it's an open source project that's building the orchestration layer for exactly that, hiring a team of AI agents. So I sat down with Dota, he's the creator, and it's one of the first times he's publicly talked about how to use his product. We broke down exactly how to use Paperclip in practice and what a zero human company could actually look like using Paperclip. Enjoy the episode.

[00:53.65 - 01:01.84] (SPEAKER_3) Dota is here, well, his AI avatar is here, and we're gonna be going through Paperclip, the viral, you know, what are you calling it?

[01:02.50 - 01:14.63] (SPEAKER_2) Yeah, so it's a agent orchestrator for zero human companies. So it's a tool that you can use to put in your ideas and manage a company of agents.

[01:15.55 - 01:18.93] (SPEAKER_3) Okay, and by the end of this episode, what are people gonna get out of this?

[01:19.25 - 01:29.31] (SPEAKER_2) Yeah, so by the end of this episode, you will be able to know how to get Paperclip up and running and use it to manage a team of AI agents to help you with your business.

[01:30.23 - 01:41.05] (SPEAKER_3) Okay, and you're not going to hold back from people, right? You're going to give us the unfiltered how to get started, how to get the most out of it, and maybe where the future of this product is going, right?

[01:41.44 - 01:54.30] (SPEAKER_2) Absolutely. Yeah, I'll give you my best tips. You know, I think there's a lot of tricky things when it comes to using AI agents and we'll talk about it. We'll talk about ways to keep them moving. We'll talk about ways to get quality work. I'll give you all my best details.

[01:55.88 - 02:01.76] (SPEAKER_3) And just I have to ask, like, why are you an avatar and why are you not showing your face?

[02:02.60 - 02:23.17] (SPEAKER_2) Oh, yeah. So, yeah. Before I worked on Paperclip, I was working in NFTs and the Dota persona has just been my online persona ever since. Okay. You know, Naval always says the best outcome is to be famous, but nobody knows you.

[02:25.01 - 02:31.83] (SPEAKER_3) I understand. And listen, you got good hair, so I'm not judging. All right, let's get into it.

[02:32.29 - 02:55.77] (SPEAKER_2) All right, yeah. So let me talk about Paperclip. So Paperclip... Here, I can show you this dashboard. This would be the dashboard that I use to manage Paperclip itself, which is pretty involved. So let's take a step back. So the idea with Paperclip is it is a tool for, the tagline is zero human companies. Now, I think that is maybe a bit aspirational. I'm sure you guys have seen tools like Pulsia where

[02:57.91 - 04:08.62] (SPEAKER_2) you give it your credit card, it creates business ideas for you and Paperclip is designed to have a little bit more control right now because it's designed for work that you're really accountable for doing. The idea behind Paperclip is that you're really managing your business goals. So it's not, you know, on one end you might have something like Pulsia, it's totally automatic. On the other hand, you might have like an AI coding tool where there's a bunch of tabs open and you're managing pull requests. With Paperclip, your idea is you're gonna manage business goals. You define your goals, you hire a team, and then you approve what they're doing and they go and they work on it. So an interesting thing about Paperclip is that it's bring your own bot, right? So you're already starting to see the labs come up with project management tools. You have OpenAI, you have Anthropic, With OpenAI, they have Symfony. With Anthropic, of course, they're releasing new project management tools every day. With Paperclip, you're able to bring your own bot. If you use Cursor Cloud, if you use OpenClaw, if you use Cloud CLI, like I would say that all the programmers that I know or all the like entrepreneurs that I know

[04:09.69 - 04:39.57] (SPEAKER_2) are using lots of different models because they all have such a different personality and that's one of the key things about Paperclip is that you can bring your own agent into the system. So yeah, Greg, one of the things I thought we could do is we could go to your idea browser. And we could look here and we could just try to decide something from the idea browser that we could try to use as a case study. So I don't know, what's one of these that you think might be

[04:41.82 - 04:42.52] (SPEAKER_2) a good option?

[04:48.33 - 05:00.86] (SPEAKER_3) I mean, there's a few really interesting ones. Like I like the, you tell me, I'll give you two and you pick. So scroll up. So if you go down, there was a finance app that builds money habits in three minutes a day.

[05:02.17 - 05:02.37] (SPEAKER_1) Okay.

[05:02.85 - 05:05.80] (SPEAKER_3) That's one option. And then the other option, if you scroll down.

[05:06.30 - 05:06.40] (SPEAKER_1) Yep.

[05:08.30 - 05:15.82] (SPEAKER_3) The flight compensation recovery agent for frequent flyers. Both of those I think are great ideas.

[05:16.20 - 06:09.90] (SPEAKER_2) Okay, nice. Yeah, let's try a finance app that builds money habits. So one of the things I noticed actually when I was testing this out, if you just right click, you can copy like pretty much a good description from this, more than this. So here we can come in here, like what do we wanna name our app? We'll name it. Moolah. Moolah, okay, great. And what is this company trying to achieve, right? So this text box, I suppose is a little small, but we'll just paste it in and we'll come back and we'll look at this in a second. After you write down what you want your company to do, you create your first agent. So Paperclip right now best works when it's on your local machine and especially if you already have something like Claude Code or Codex installed. I think these tools are really important for really any agent-driven entrepreneur. I'm guessing pretty much everyone in your audience has at least like Claude Code or Codex installed, right?

[06:12.26 - 07:13.46] (SPEAKER_2) We recommend that you use one of these two for your CEO, which would be your first agent, but we do support other agent types, right? You can use open code, which means you could use really any model that you have on open router. So you've probably seen open router. They have like, what is it? Leaderboard that kind of shows the most popular, yeah, the rankings. They have the AI model rankings. So you can use any of these models with Paperclip. I think You're gonna get the best results with Paperclip if you use a Frontier model for your CEO, but then maybe for other tasks, you can get away with a cheaper model. A hot tip is OpenRouter actually often has free models. So there's been, this Hunter Alpha model was free for a couple of weeks, the StepFlash free. So if you have work that can be accomplished by a free model, right, which would be sort of, you know, not all work can, you can use it and get free tokens. Also the PI coding agent, whatever. So it basically depends on some of these existing agents

[07:14.88 - 07:20.43] (SPEAKER_2) to operate. This one's actually gonna run on my local machine. So we'll just go next.

[07:21.41 - 07:26.94] (SPEAKER_3) And do you recommend doing local or how should people think about this? Yeah, so right now,

[07:30.41 - 08:28.00] (SPEAKER_2) Paperclip mostly works when you run it locally. We're working on doing a cloud deployment. So either you can self-host it yourself, because it is open source, or eventually we'll provide a hosted solution for people that want to do that. But I think local is really how most people are doing a lot, everything with Paperclip right now. Yeah. Cool. So the first thing we want to do is give our agents something to do. Hire your first engineer and create a hiring plan. So you are the CEO, you set the direction for the company, hire a founding engineer, write a hiring plan, break the roadmap into concrete tasks and start delegating work. So you can edit this if you want. You know, maybe your business doesn't need an engineer. Maybe you're like doing marketing sales. You can sort of adjust this depending on what you want. But you know, having a founding engineer is helpful because almost every sort of online business needs to do a bit of coding. So we'll click next here. Okay, we've got our company, our plan and it's kicks off. So

[08:31.16 - 09:21.07] (SPEAKER_2) What you have here is along this sidebar, we've got different companies. Paperclip is made to run as many companies as you want to. So I'm running Paperclip itself in here. I'm running Forgotten Runes from here. I've got a couple other companies that I'm like, you know, different apps that I'm working on. And here we've got our new entry for the Moolah company. You can see right here, we've got this dashboard. Part of the thing with Paperclip is that it will track the monthly spend and it tracks all of the work your agents do. I mean, I built Paperclip because I was using Cloud Code to build my companies and I would have 20 or 30 Cloud Code windows open all at once. And I couldn't remember what any of them were working on. I would set them to run over the weekend and I come back and I had no idea what anyone did.

[09:23.30 - 10:09.79] (SPEAKER_2) I couldn't remember what they were supposed to do and they had spent all my money on all their tokens. My budget was busted and I didn't know what was actually accomplished. And so Paperclip is designed to solve those problems. It actually tracks your monthly spend that you have in tokens. Everything that happens is done through issues. So right now we have this first project here and it hires our first engineer. These things sort of take a while. Here we go. we've already got our founding, our hiring plan installed. So immediate hire, founding engineer, you know, a roadmap breakdown, et cetera, et cetera. You know, what it actually is for this call doesn't really matter, but you could look in here, you could edit it, give it feedback, give it comments. So

[10:12.59 - 11:09.17] (SPEAKER_2) what happens in Paperclip is your agents have tasks that get created and then, you know, they work on them. I mean, that's, it's as simple as that, right? And a paperclip sort of orchestrates this idea that each agent, each task can only be handled by one agent at a time. So you're not going to get this kind of conflict of agents stepping on top of each other. Okay, look here, we've got something in our inbox. Okay, hire agent, our first engineer. There's a request from our CEO to hire an engineer. Now, As you get more comfortable with Paperclip and how your agents are acting, you can turn this off and let your agents hire agents automatically. But for sort of these like defaults, we've said, you know, a lot of people are getting started their first time. We want to approve this manually. So we just approved that our CEO can hire his first engineer.

[11:12.06 - 11:15.04] (SPEAKER_3) So is that sort of the big mindset shift with

[11:15.08 - 11:18.17] (SPEAKER_2) Paperclip instead of, you know, thinking

[11:18.43 - 11:21.97] (SPEAKER_3) of jobs to be done, you think of hiring agents?

[11:23.93 - 11:49.04] (SPEAKER_2) Yeah, I think one of the things, instead of thinking about like the details, the goal of Paperclip is that you're thinking at a higher level. Like you think of yourself as like the board and you should be talking to the CEO and saying, here are high level goals. Here's the MRR that we wanna reach. Here's like what we wanna achieve. Now I'm asking you to make a plan and institute what needs to happen

[11:51.40 - 12:37.22] (SPEAKER_2) within the company. So you can see here, we've hired this engineer and now we've got like five live tasks actually happening here. So let's look in a bit more deeply and see what's going on. So if we click on the issues, you can see we've got more issues. Set up the scaffolding, continuous integration, do progress tracking, the user auth and onboarding, build a core daily loop, right? So the agent right now is working on these things. The engineer is. Now I can see right now that the engineer is actually just working on one of these. So I might go in here and I can up the concurrency. So whatever, there's advanced settings in here where you could say, you know, run four engineers at once and it's a little bit in the weeds, but...

[12:39.51 - 12:50.46] (SPEAKER_3) So wait, going back to that, because I know it's the weeds, but the configuration, like should we spend any time in here? Sure. How should we be thinking about this?

[12:50.94 - 14:07.35] (SPEAKER_2) Yeah, so one of the key things that you want to be able to do with your agents is you need to configure them with a bit of persona. So the paperclip right now gives you a default persona for your CEO. So, If you look here, it says, you know, you are the CEO. Here's how we expect you to use memory. We use a memory system by default that just stores your memory in files that was designed. It's using like the para memory system, which is like, I think, Diego Forte's invention that this skill is from Nat Eliason. He runs the Felix bot. So it gives your CEO a default memory. Now, agent memory is a really, involved topic. There are a lot of different choices which I'm happy to talk about, but this gives you a simple default. And then you give us some safety considerations, right? Don't exfiltrate my secrets. Here are some other things that I want you to look at. One of the key things that you wanna look at is the heartbeat. And here's the CEO's heartbeat checklist. So when you think about AI agents, here's a tip about using AI agents with paperclip or anything. Have you ever seen the movie Memento?

[14:08.99 - 15:30.80] (SPEAKER_2) It's like a- Of course. Yeah, yeah. So if for people who haven't, Memento, the Memento man, he wakes up every morning and he is like really capable, but he can't remember where he's at or where he's doing and he has to leave himself a little notes, right? Your AI agents are Memento man. They wake up, they know how to fight, they know how to drive, they know how to like just take care of themselves and spend money, but they don't know who they are, they don't know where they are, they don't know what they're supposed to be doing. And so what you need to do is actually write down, give them little Polaroids or write tattoos on their arm on who you are and what you're supposed to be doing. And so the heartbeat basically means like when you wake up as an agent, what are you supposed to do? And this gives you these instructions. So fetch agents me, confirm who you are, learn who you are, read today's plan, look for your assignments, check out the work, and then break it down into tasks and extract your memory and then you're done, right? So these are your responsibilities. I would say that, you know, Paperclip has been out about three weeks and we are already improving on this on a daily basis. You know, one of the key things that you always have to do with your

[15:32.48 - 16:33.47] (SPEAKER_2) agents is you really wanna set up a way to of evaluate the quality of the prompts that you're giving them and this is really like a new field that a lot of people haven't it hasn't been figured out yet we'll be building more tools in paperclip for helping you do that but really how a lot of people just do it practically is when it does something you don't like you come in here and you say rule like like make sure you remember to set you know like if it's forgetting to set like a win condition like make sure you set like a success condition for every task and ask the developer to have QA review it, right? Like I might be using this and I realize he never defines what success looks like and he never asks QA to review it. And I'll literally just like add that line in here and then save it. And then, you know, typically you'll get a bit better results. Which by the way, I think is something that we should have our CEO do. So I'm gonna ask him to hire

[16:34.96 - 17:37.71] (SPEAKER_2) a QA person to help review the work. So that's another thing, like, so this is another way that you use Paperclip is whenever you have an idea for something, just ask. The CEO knows how to use Paperclip very, very well. And if you're having trouble, if you wanna set up a new project, you wanna set up, you improve your organization, you wanna make a plan, you need advice, you just ask your CEO to do it. So I'll create this issue, let him work on that. Another key way that you might wanna configure your agent would be with skills. So if you've tried to use OpenClaw, for example. Okay, so let me talk about OpenClaw for a minute. OpenClaw is insanely powerful, right? It's such a beautiful piece of software just taking the internet by storm. It's really the first time that if ChatGPT was the first time people

[17:39.05 - 18:46.61] (SPEAKER_2) realized that AI could talk, OpenClaw was the first time people realized AI could act, like that you could actually have AI act on your behalf. I would say that Paperclip is aiming to be the third moment where you realize AI can do real work that you're accountable for, but that's the future. Like with OpenClaw, one of the things that's amazing about it is that it can just do so much for you automatically. But the problem that people run into is like, if you use OpenClaw for two or three or four weeks, you start to realize that it kind of like falls apart. You don't really know what it's doing. You don't really know what it can do. It breaks and you don't know how to fix it. And so Paperclip can use OpenClaw as an agent, but Paperclip is designed to give you a bit more accountability into what everyone's doing. You can break your agents up into different personas, and you can also give them different skills. The best way to find skills would be skills.sh. Maybe not the best way, but it's one of the most popular.

[18:48.08 - 18:48.52] (SPEAKER_2) Have you used this before? Yeah.

[18:50.80 - 18:59.92] (SPEAKER_3) My question here is how do you know you're not installing skills that are, you know, have bad stuff in it? It's a problem. Yeah,

[19:00.76 - 19:23.80] (SPEAKER_2) it's a real problem and it's something you have to be careful with. I don't think anyone solved that. One of the things that skills.sh has is they do have some degree of security audits. Yeah. So they have these badges. So I think that that's as best as you can do probably for now.

[19:24.42 - 19:48.08] (SPEAKER_3) And I mean, you can, just because it has a lot of GitHub stars doesn't mean it's, you know, 100% secure, but it does give you directional kind of, it's a data point, right? If it has, if the remotion, you know, skill has 100 plus thousand stars, for example, chances are it's likely that there's value there.

[19:49.08 - 20:16.23] (SPEAKER_2) That's right, that's right. So what we can do if we wanted to, if we did wanna make a video about this, right? We can copy this here and we can go to paperclip. There's a couple of things that you could do. You can, your skills are organized by a company. So we should be able to paste this here. Or if you can't remember that, you can just ask your CEO, like add the re-motion skill or whatever, but we don't need to do that right here. We can just click add.

[20:18.42 - 20:50.19] (SPEAKER_2) Yeah, there we go. So now we've got the ReMotion skill installed into our company. And this actually keeps track of, like you can check for updates if the skill gets updated, et cetera, et cetera. Something that I might often do, like I might do is I might say, hire a video editor and give them the ReMotion skill and I would paste the, URL and the CEO knows if you sign the CEO, he knows how to do this.

[20:52.83 - 21:02.01] (SPEAKER_2) For the sake of demo, we'll just wait because we don't need to do that this second, but I'm just telling you that's how you use Paperclip, just ask the CEO to do things for you.

[21:02.61 - 21:03.91] (SPEAKER_3) So I have a question

[21:03.95 - 21:04.71] (SPEAKER_2) about that specifically.

[21:07.11 - 21:32.25] (SPEAKER_3) The re-motion skill, I've used it and sometimes I've gotten good results and sometimes I've gotten bad results. The way I've gotten good results, the best possible results, is giving it the most possible context, the most possible references. My question is, if I'm going to hire a video editor and give them the re-motion skill, how do I ensure that this is a top 1% video editor using Paperclip? I

[21:37.70 - 22:02.52] (SPEAKER_2) you can never get around the idea that you have to provide that context. Ultimately, like Paperclip is not going to, on its own, write that context for you. That said, it does have tools that can help. So when you have issues, you can have them, we can hire our QA agent.

[22:05.48 - 23:04.82] (SPEAKER_2) In your issues, We do have documents and we're going to add features to do a better job at like organizing the documents, organizing the artifacts that you have within Paperclip. We'll do that. But of course your agents are able to access pages anywhere you want. So for example, on the Paperclip website, I have a brand guide. Yeah, the brand identity. So when we're asking this question, which is like, how do I make sure that my agent makes a video that's good. One piece of that is like, do you have a brand guide yet? And you can ask your agent to do this, right? So I would say for kind of moolah, we haven't necessarily gotten there yet, right? Our agents are still kind of working, but eventually what you would do is you would create an issue, create me a brand guide, and it would give you the URL and you would look at it. Then the other part would be, is I might say, well, why don't we do this, right? Let's say,

[23:08.19 - 23:58.46] (SPEAKER_2) let's plan a 60 second re-motion video about Moolah showing the key pitch that we could share on Twitter. And we'll assign this to the CEO for now, because we don't have a CMO, but maybe we should. Maybe it should be in another project, but whatever, we'll get there. So I'd say make a plan for this. Don't make it yet, but we need a video demoing the product and showing the pitch. It needs to be animated. Needs to be animated and pretty. Agents don't really like care about typos, so you don't have to care that much about it. So

[24:00.50 - 24:33.49] (SPEAKER_2) whatever, we'll let that run and we'll come back a bit later. One of the things you'll notice is that our monthly spend right now is $0, even though we've been doing all this work. Part of that is because I'm using my Codex subscription or Claude code subscription. Actually, I'm not even sure which model we're using for these. It might be Claude. Oh yeah, look at this. Our agent, yeah. So our CEO is using the Claude Opus and you are able to use your subscription as well as API credits if you want. And

[24:35.75 - 25:16.83] (SPEAKER_2) That's why you're seeing here that the costs are zero. It's a little bit of, you know, you're still using your kind of inference for your subscription, but if you hooked it into something like open code or we're using like pure pay per token values, you'd get kind of real dollars here. Okay, we've hired our video editor and let's check and see if he was given the skills. Yeah, so there you go. He has the re-motion best practices skills enabled. Our CEO is still working on planning the video. So we'll just let him kind of work.

[25:18.11 - 25:24.94] (SPEAKER_3) Doesn't seem like you have the context of firing a CEO, firing an engineer, firing a QA agent. Is that correct?

[25:25.52 - 25:30.93] (SPEAKER_2) No. So yeah, you can. Yeah, you can come in here to configuration. And let's see. Oh, where's? Oh, let's see here.

[25:33.71 - 25:35.62] (SPEAKER_3) I mean, I hate to be that guy, but. No, right here,

[25:35.86 - 25:37.92] (SPEAKER_2) we got terminate. You can terminate, yeah.

[25:38.28 - 25:40.32] (SPEAKER_3) Okay, well, don't do it, but you know.

[25:42.34 - 25:43.46] (SPEAKER_2) He has had a chance, yeah.

[25:43.94 - 25:47.84] (SPEAKER_3) Yeah, give him a shot. Give him a 30-day cure period at least.

[25:48.36 - 26:25.95] (SPEAKER_2) Right, yeah. So some of the other things that you can do with Paperclip is this idea of shareable companies. So let me take a step back, which would be, It is not that clear how to structure your company in a way that operates really cleanly and creates good results, right? Everybody who's sort of tried to one-shot a new startup with AI, you realize like it's super fun for the first half an hour and then it just kind of falls apart. There are a lot of new patterns that are coming out around

[26:27.97 - 27:21.42] (SPEAKER_2) like agentic design patterns. OpenAI has a blog post where they call it harness engineering, but it's just a fancy way of saying like ways to have your agents interact with one another that will help you get better results than just trying to quote unquote one shot results. So these patterns are still being developed. I would admit that I'm even learning them as I go. A really basic one would just be like having a process within your organization where After the engineer creates something, he asks QA to QA it. This is especially important for like web apps where you need to like click on something and make sure that it actually works. So for example, you know, in here you can like at mention the CEO or at mention a project, you know, like the onboarding project. And this was like a really, you know, you see it all the time, but it,

[27:23.45 - 27:50.41] (SPEAKER_2) for whatever reason, my agents had a hard time coding this. Funny, I can even see here that the pills have a different height and that really annoys me. So like what I might do is I would go into paperclip and I would actually post this screenshot here and I would say, the agent mentions pill is misaligned with the like project mentioned pill.

[27:54.55 - 28:29.06] (SPEAKER_2) fix it. Right. And I'm going to assign this to, uh, the Claude Coder for the paperclip app. And I'll say, you know, when you're done, pass it to QA, uh, to get eyes on it and verify it works here with a screenshot. Now, listen, if you're going to run a zero human company, you cannot be managing your apps at that level, right? Like I'm actually acting not even as a board member or CEO, I'm actually acting as

[28:31.22 - 29:15.34] (SPEAKER_2) like a design PM or something. And so there is kind of this like structure that needs to be built where you should have a design agent who's already looking at the website and detecting that stuff. And so that way you don't have to be kind of micromanaging your agents. And I would say, we'll get to that, right? You basically have to make sure that you're ready to spend the tokens to do that. And you also need the evals to make sure that your designer sort of shares your values in terms of how you want the app to work. I would say that like, even the models today, the best like GPT 5.4 or like Opus 4.6, some of their taste is still not quite there. And that's why

[29:18.55 - 29:42.86] (SPEAKER_2) that's where a lot of the secret sauce is. That's where you're actually gonna write your own skills. And that's where, because you're basically going to impart your own taste. Like AI can do everything except know your values. And so you actually have to become more aware of your values and find out how to communicate them back. Which

[29:42.88 - 29:43.06] (SPEAKER_3) is,

[29:43.72 - 29:44.22] (SPEAKER_2) even in a pre-AI era,

[29:47.71 - 29:59.32] (SPEAKER_3) the concept of a good leader, of a good manager, of a good CEO, of a good founder is very much someone who can clearly communicate their values and taste, right?

[29:59.91 - 30:01.24] (SPEAKER_1) That's right.

[30:01.98 - 30:35.52] (SPEAKER_3) So not much has changed except the vehicle to doing it has changed. Instead of hiring employees, you're hiring agents. I had a question before we move on. I had a question if you know, if you go back to the Paperclip project, which by the way, it's so cool that you use Paperclip to build Paperclip. I expect nothing less from you, obviously. But you were talking about it's important to hire an agent for this and an agent for that. How many agents do you have for the Paperclip project? Like, are

[30:35.54 - 31:11.79] (SPEAKER_2) we talking? Not that many, actually. So this would be the org. It's actually a little hard to see here. Yeah. And yeah, I would say that it is growing all the time. So we've got the CEO reporting to him would be a CMO, a UX designer and a CTO. And I use different agents for different reasons. I would say that the cursor coder and the clod coder would be my kind of workhorse. They're using the frontier models on my subscriptions. Then I have a QA.

[31:14.26 - 31:38.76] (SPEAKER_2) engineer who has both the Claude browser installed as well as there is a skill called Agent Browser, which is, it basically gives your agent access to a web browser in a way that is a little bit faster than using Chrome. Like if you've used Chrome with Claude code before, I'm sure you've seen it like pops up a Chrome window and like takes over your computer and if you click on it, you mess it up. And so that's the QA.

[31:42.25 - 32:35.90] (SPEAKER_2) I also have, I'm starting an evals engineer. So evals would be basically just a way of saying like, how do we start to kind of like, how do we do performance reviews on our agents and be able to go back and reflect on what they did? Paperclip is gonna be building tools where you can look at your past issues, look at the feedback that you've given your agents and your agents will be able to learn from that, right? If you find that you're giving the same feedback over and over, we're gonna learn that and you won't have to make the same mistake twice. We've got a UX designer who kind of has context around what I like for design. I would say that's definitely a work in progress. And then we're starting to build out the marketing organization, right? Starting to build a blogger, a content strategist. You know, one of the things that we just added this week is the idea of routines.

[32:38.01 - 33:05.17] (SPEAKER_2) So I would say that like using Paperclip to manage Paperclip is not where I want it to be. For example, we're adding new things to the code every day. We need to have someone who looks at all of the things that changed in code and crafts a Discord message that we can share in the Discord. In fact, we should hook it up as a bot where it like automatically posts it in the Discord, right? So maybe we can even set that up right now as I would say,

[33:09.12 - 33:27.19] (SPEAKER_2) create a discord message on everything that, uh, that was merged into the main branch, uh, uh, yeah, into the like master branch of the code today. So is this, uh, is this interesting to work through?

[33:27.84 - 33:28.76] (SPEAKER_3) Oh, a hundred percent.

[33:29.18 - 33:51.43] (SPEAKER_2) Okay, great. So we'll give this to, I don't know, the content strategist, I suppose. And this will be for the paperclip app. Uh, Here we go. So here's how I would actually do this. I would say, every day, we put work into Paperclip.

[33:53.77 - 34:14.82] (SPEAKER_2) We're merging pull requests from the community and adding features. We want to have a Discord channel where we post the updates. in a community formatted form.

[34:17.94 - 34:48.85] (SPEAKER_2) We especially want to celebrate our community members who contribute. So make sure you call out everyone who added something that was merged. We do take the weekends off sometimes. So if there isn't anything, you can just do nothing. Okay.

[34:51.25 - 35:11.53] (SPEAKER_2) Read the GitHub changes for the last 24 hours for this. Okay. I know that took a little bit of time, but the repo is here. So you can find the paperclip repo here. It's all open source. We've got... Yeah, 500 pull requests that we're working on. We've got 30,000

[35:13.59 - 36:16.58] (SPEAKER_2) stars. So there's a lot of like motion happening in this repo that we wanna be able to kind of celebrate every day. So fine, I think this is good, good enough. Like, oh, this is what I would say is eventually we'll post it We'll post direct to Discord, but for now, just post in your issue. Okay, so I'm gonna create this routine. Then from there, I can do a trigger. I can say, you know, every day at 10 a.m. I add a trigger here. We can run it right now and we can see what was actually run. Now, this, a routine, right, is actually almost like a template of an issue. It's an issue that you're going to like rerun over and over and every day. But you still, with Paperclip, get that same kind of tracking where you're able to see for this particular day when we...

[36:19.38 - 36:35.66] (SPEAKER_2) decided to run this, what happened? How many tokens did I spend? What did the agent actually do? What did you find out? So you get, instead of just like having some job that runs in the background that you have no tracing over, every single task that Paperclip does, you can go back and look and make it better.

[36:36.18 - 36:40.32] (SPEAKER_3) Is Paperclip the most successful Paperclip project

[36:40.96 - 37:34.80] (SPEAKER_2) that you know of? So I guess that goes into the issue of like, so who's using Paperclip today and what are they doing? One of the things that we're finding is like, so Paperclip has been out not even three weeks. We're finding that a lot of folks that are having success with Paperclip are using it to help manage AI business, AI in their existing businesses, right? As much as the tagline is like, run a zero human company, We're finding people who already have, you know, they already have a marketing firm, they're setting up agents. One person who's using it has a security review company and they used Paperclip to do their own security reviews on Paperclip itself and they're using it to help manage their clients for like automated security reviews. So, you know, we just had a,

[37:37.81 - 38:41.33] (SPEAKER_2) There is like a dentist just posted this week that he was using Paperclip to organize all the work that he has for a foundation that he's working on and managing his family. So we're finding a lot of these kind of maybe untraditional long tail uses, like even like blue collar. Like I have a friend who he runs like a roofing company and they're, we're exploring using paperclip to help their like sales agents find leads, right? So you have this idea where you want to find an area where there may be recently was hail and it's an area that like, where they're probably gonna have insurance, maybe a nicer area where they're willing to replace their roof or spend the money to do that, right? And so you can use Paperclip to say, well, go gather all the satellite imagery, go gather all the hail data, come up with these, create an app where you might be able to give your sales agents a better chance at kind of closing the deal, right? So to answer your question most directly, I would say that Paperclip

[38:42.87 - 38:54.50] (SPEAKER_2) has the most GitHub stars. But well, Paperclip hasn't made any revenue yet. So I would say the companies that are making money that are maybe more successful, arguably.

[38:55.58 - 38:55.74] (SPEAKER_3) Yep.

[38:57.38 - 39:42.62] (SPEAKER_2) Cool. So one of the things that we are shipping probably by the time people are watching this is the ability to import and export companies. So for example, we have, I can show you this repo. Yeah, this'll work. So for example, you've probably seen Gary Tan has his G stack, which is a set of skills that he uses where you can do office hours like you're talking to Gary and his engineering and his style. We have a tool which is not in the main branch, but it will be by,

[39:45.51 - 40:09.97] (SPEAKER_2) March 25th. Where what you can actually do is install his company into your paperclip or like a form of his company, which will have all of the agents, all of the skills that you need. So there's other repos like this that you've seen. So the superpowers repo or agency agents, right? I'm sure many of you guys have seen this repo. It has 60,000 stars.

[40:12.83 - 41:13.28] (SPEAKER_2) where there's some over a hundred agents and you can import them all into Paperclip with all the same skills. And when it does this, it's not actually like copying the skills, it's actually referencing these remote repos so you can import any upgrades. There's a game studio, yeah, the Donchitos Game Studio, where there's a creative director, producer, technical director, there's all sorts of skills around creating assets. So ahead of time, I imported this already. And I asked them to create a bullet hell game in Godot inspired by Vampire Survivor, right? And so they start to plan the work and I paused it because he was using too many tokens for me right now. But if you wanna make games, yeah, you can basically have this massive game studio running on paperclip. Now, the obvious question is like, yeah, but does it work? right? Does this structure actually work? And I would say that like,

[41:14.62 - 41:55.20] (SPEAKER_2) it's just completely unproven at this point, right? Because there's never been a piece of software like Paperclip where you could go to these repos that have, you know, 100,000 GitHub stars and 300 agents. And it's like, there's no evals for them. There's no like, there's no runtime. There's no runtime other than Paperclip to actually put these agents into an organization and test it out. And so that's really where the future is. If you, the future of like agentic programming is you download paperclip and you create the organization that you've actually tested that actually works. It actually does create the TikTok marketing agency end to end. And then now you can share it if you want to, or just use it yourself. Right?

[41:56.42 - 42:12.44] (SPEAKER_3) Yeah. Well, this is the sort of idea around, uh, yes, I can go and create higher agents from, from scratch, or I can go and hire, a proven team or acquihire a proven team and bring them into my paperclip instance.

[42:13.02 - 42:14.80] (SPEAKER_1) That's right. That's right.

[42:15.10 - 42:45.46] (SPEAKER_2) So yeah, so that's paperclip in a box. I mean, you know, I can answer questions that you have. I think that's where it is today. You can use any agent that you want. And really just it's open source. The community has a Discord server. I think that like there's still a lot of rough edges, things that we wanna work out around. Artifacts, having better onboarding. We'll add a CEO chat, so that way you're not creating issues for every single thing. You can just chat with any agent.

[42:47.49 - 43:26.28] (SPEAKER_2) We're working especially on, my favorite feature that we're working on right now is called Maximizer Mode. And in Maximizer Mode, you basically don't really care that much about token spending. You're saying, I wanna make sure that the CEO, the CEO makes sure someone is working all the time. Like if I ask you to build the bullet hell game, you do whatever it takes to make sure that you have all the team that you need and that you're pressing on making it until that game is playable and you say it's completely done. So we don't have that today in paperclip, but give us a couple of weeks and you'll be able to use the paperclip maximizer.

[43:26.86 - 43:29.89] (SPEAKER_3) When you say give us, who's us?

[43:30.67 - 43:49.30] (SPEAKER_2) Yeah, so us would be, there's myself, Dota. I also have two co-founders, Devin and Scott. And then also the community who is just doing an incredible job at contributing just every day. We have so many pull requests, we can barely even handle them.

[43:49.73 - 43:51.59] (SPEAKER_3) And is that Devin Foley by the way?

[43:51.89 - 44:04.78] (SPEAKER_2) Yeah, absolutely. Yeah. So yeah, he was at... Slack early on and at Figma early on. And then also Scott Tong, who was head of product design at Pinterest.

[44:05.26 - 44:32.48] (SPEAKER_3) Cool. So it's not just an avatar. It's proven founders. I know Devin from back in my days in San Francisco. I think he actually invested in my last company. So I do know him and he's a great guy. So it's people who've built startups before, scaled them. And it's cool to see what you all have built. You know, did you expect, I mean, I'll end it with this. Did you expect it to go this viral?

[44:35.04 - 45:17.23] (SPEAKER_2) You know, I wanted it to do well because I knew it was good and I knew it was something that I wanted. But I would say I didn't expect it to go as viral as it did. It really struck a chord with people. I think that like the big question in everyone's mind is like, Will you need something like Paperclip in a year from now? Will the underlying models get good enough such that you don't need custom software? And I think that's an open question for everyone really. Like it's not just Paperclip that would succumb to that. But I think that Paperclip is built to sort of survive this kind of, I don't know what you wanna call it, the bitter lesson, which is that the models will always kind of outpace how humans do things.

[45:19.33 - 46:05.11] (SPEAKER_2) I think that like, if we're going to find that AI takes, unfortunately, a lot of people's jobs, you still need a piece of software that helps manage the jobs that are left. And you still, like, if I'm going to be able to not have 10 engineers under me, but I'm actually managing 10 AI agents or 100, you still need software that's going to help you manage the taste and the organization at scale. So I do think that Paperclip will have a bit of staying power because it's not fixed to one agent. It's actually operating at this higher level of just what do you want to do? And I don't know that like, what do you want to do will ever really change.

[46:05.45 - 46:40.30] (SPEAKER_3) Cool. I'm watching. I think it's really interesting. And you know, when, when it first came out, I hit you up right away. Actually you hit me up. You're like, check this out. And I was like, whoa, this is crazy. And I'm happy you decided to come on the pod. I had to beg you, but you came on and I'm glad you did. This has been really, really interesting. I'll include links on where you can follow Dota, where you can sign up to paperclip, play around. And thanks for coming on the Startup Ideas podcast, my friend. Thanks for having me. Thank you.

---

*Сделано в [Whisper AI](https://t.me/WhisperSummaryAI_bot)*
