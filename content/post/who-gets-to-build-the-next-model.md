---
title: "Who Gets to Build the Next Model?"
date: 2026-12-21
draft: true
tags: ["AI", "distillation", "governance", "competition"]
summary: "I think frontier AI labs should have to sell research and distillation access to their direct competitors. I’m quite happy to go to the back of the queue."
images: ["/images/eisenhower-atoms-for-peace-1953.jpg"]
locale: "en_US"
showtoc: false
---

In April I wrote about a thought experiment I’d been running on a hike above Glyfada. I tried to figure out [what a company would do with the best AI model in the world if it decided against selling it](/post/what-if-the-best-ai-model-isnt-for-sale/). I spent most of that article on consultants.

I missed a fairly obvious customer. Your competitor.

*I work for OpenAI as an Applied AI Engineer. These are my personal views. I’d apply everything I’m proposing here to my employer.*

On 18 December, [Anthropic’s Sam McCandlish announced](https://www.anthropic.com/news/expanding-safeguards-ai-research) that starting with its next Opus model, the company plans to block assistance with research on pretraining large language models. Reading through the list, I got stuck on one word. Tokenizers.

Say I want to find out how much it costs to teach a small language model Greek. A tokenizer splits the text into the units the model processes. With a different tokenizer I might get the same Greek newspaper article into considerably fewer tokens. Would I get an equally good model for less money? I’d have to train it both ways and find out.

As I read the announcement, helping me design that experiment falls squarely within the restriction. The size of my model makes no difference. Anthropic says its apps will switch to an earlier model for blocked work. API developers can opt in to that fallback.

I suspect quite a few of the people [saying they’ve cancelled their subscriptions over #DeClaude](https://officechai.com/ai/declaude-anthropic/) will be back when the next impressive Claude model comes out.

Anthropic says it has already changed how it trains publicly released models to slow their improvement at certain kinds of AI research. Its internal research models are exempt from those limits. If I can use my best model to help me build its successor and you have to use my previous model for the same job, how many generations before you can no longer catch up?

## The part I’d happily put at the back of the queue

I’d require frontier labs to offer two APIs, both open to accredited researchers, including direct commercial competitors.

Yes, I’d require OpenAI to sell that access to Anthropic. And vice versa. For an approved experiment I’d expect access to the capabilities the lab uses for the same work internally. Otherwise I’ve just legislated the right to buy last year’s model.

With the **research API** I could get help designing the experiment, writing the code and figuring out why the results look odd. I could finish the whole exercise without a single answer from Claude ending up in my training data.

Now I want a model I can run locally to answer questions in Greek. I have the questions. I pay to have a much more capable model answer them. I check the answers and use the good ones to train mine. That’s one form of **distillation**.

[Anthropic describes distillation](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) as a legitimate technique in the same article in which it reports large-scale extraction through fraudulent accounts. Its [commercial terms, section D.4](https://www.anthropic.com/legal/commercial-terms), restrict using the service to build competing products, including training competing models, without express approval. [OpenAI’s usage policies](https://openai.com/policies/usage-policies/) prohibit using its models or outputs to supply training data or feedback for alternatives to its models or services, subject to exceptions expressly allowed by the applicable agreement.

On the application for the **distillation API** I’d like to be able to spell out what I intend to do. If this works, I’m going to sell my model to some of your customers.

That’s the licence I want to buy. You can prohibit that use on your regular API. You can keep your model weights. Charge me for the work, make a profit and by all means put my batch at the back of the queue. If you have spare capacity at three in the morning, be my guest.

I made that sound fairly simple [on LinkedIn](https://www.linkedin.com/posts/falko-sieverding-universalamateur_declaude-share-7540770573279485952-vVDU/). Try writing the invoice.

## Who pays for the experiments that failed?

Having paid for all the experiments that went nowhere, you finally have a model worth selling. Along comes Falko, waits until he knows which model works, pays for a couple of nights of inference and competes with you. Even at a very healthy margin on those two nights, why would you finance the next round of experiments? For that matter, why would I?

In [Verizon v. Trinko](https://www.law.cornell.edu/supct/html/02-682.ZO.html) the US Supreme Court raised precisely that objection to compulsory sharing. Congress had imposed specific obligations on telecoms providers to give competitors access. The Court rejected the antitrust claim against Verizon over the way it provided that access. I’d want legislators to write the obligation for AI explicitly.

And before anybody, myself included, gets too enthusiastic about Bell Labs, the 1956 consent decree required Bell to license thousands of patents royalty-free. [Martin Watzinger and his co-authors](https://www.aeaweb.org/articles?id=10.1257/pol.20190086) found a lasting increase in follow-on innovation only **outside** telecommunications.

With a licence to use a patent I still have to build the thing myself. I’m asking you to keep a service running for me.

I’d let you include a share of the cost of developing the model in the licence fee. Publish how you allocate that cost, what you charge for running the job and how you calculate your margin. Let an independent auditor check the figures against your books. Give me a delivery date I can hold you to. I’m quite happy to be last in the queue, provided the queue moves.

Now assume my little company is your first customer. How much of your research budget do I get to pay for? Divide it by the number of customers you have today and I might as well give up. Divide it by the number you hope to have in five years and you carry the risk. Publishing the calculation makes it possible to argue about it. It doesn’t make the price fair.

I’d have governments buy allocations for universities, independent researchers and smaller companies. I’d also want to know how much of that research budget ended up with the very companies whose head start I’m complaining about.

I still want to compel access. I can [read the paper describing the Transformer](https://arxiv.org/abs/1706.03762) and build on the work the authors published. A great deal of what made the frontier labs possible came from people sharing their research. If only a handful of companies can afford the tools to pursue the next idea at anything approaching the same speed, that concentration of research power is reason enough for me to regulate. I don’t need an emergency.

One way of finding out how far off I am would be to give independent teams the same published result to reproduce, with and without access to the tools a frontier lab uses internally. Compare how long it takes them and what they spend on compute. If an open-weight model gets me there just as quickly and cheaply, I’ll have a hard time justifying the regulator’s bill.

## Who gets to read my logs?

In [Renting Your Own Accountability](/post/renting-your-own-accountability/) I worried about having to ask my supplier for the evidence I owe an auditor. In this case the evidence might include every unpublished idea I’ve tried, down to the ones I’ve already figured out don’t work. Imagine how much time I could save a competitor by handing over that list.

I’d verify who’s behind each application and require logging on both APIs. I’d be fairly annoyed if my supplier’s research department got to read those logs.

{{< figure src="/images/eisenhower-atoms-for-peace-1953.jpg" width="1280" alt="Dwight D. Eisenhower speaks at a lectern beneath the UN emblem, facing rows of delegates in the General Assembly hall." caption="UN General Assembly, 8 December 1953. [Preisdent Eisenhower delivers Atoms for Peace proposal](https://www.flickr.com/photos/nrcgov/14678902765/) (original title). U.S. Nuclear Regulatory Commission, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Photograph unchanged." >}}

What I like about Eisenhower’s [Atoms for Peace speech](https://www.iaea.org/about/history/atoms-for-peace-speech) is the job he wanted to give an international agency. Having asked governments to contribute some of their nuclear material, he wanted the agency to work out how to put it to peaceful use, including generating electricity where it was scarce.

Read [Articles II, III and XII of the IAEA Statute](https://www.iaea.org/about/statute). Helping countries do peaceful research is part of the job. So is guarding against military use of the assistance the agency provides. Its inspection powers depend on the projects and agreements it oversees. It has no general authority to walk into any laboratory in the world and stop the work.

I’d want governments to give a new international AI agency a dual mandate. It would accredit applicants and independently assess the risks of their projects. Its inspectors should check whether the research API actually lets me run the experiment I got approved for. They should also be able to inspect my work and equivalent work inside the frontier lab, sample confidential prompts and answers without advance notice and stop a dangerous project, even one financed by a government.

I’d keep the records separate from the supplier’s research teams, log every inspection and set a deadline for deleting the records. I’d want an independent appeal against a refusal. And if getting accredited takes a year and a legal department, I’ve just written a regulation that my employer can afford and the little Greek company can’t.

I’d give the major powers permanent seats. No country gets a veto. I have no idea how you get both the US and China to sign that agreement.

## The experiment that works

We have examples of controlled access already. [Anthropic’s Project Glasswing](https://www.anthropic.com/glasswing) gave selected organisations access to Mythos Preview for defensive security work. [OpenAI piloted Trusted Access for Cyber](https://openai.com/index/trusted-access-for-cyber/) for verified defenders. Neither example answers the question that worries me most.

Suppose a perfectly respectable university team figures out how to train a model just as capable with half the compute and publishes the paper over breakfast. Good luck taking that paper back.

This is where I think McCandlish has the better argument. Anthropic can keep a discovery to itself while it tests the consequences. Once the university publishes, everybody else gets to decide what to do with it. Anthropic also says it’s testing a 14-day wait before using new frontier models for capabilities research and supports mandatory waiting periods for frontier developers, itself included.

I’d refuse a project up front if it materially increased the risk of someone developing biological or nuclear weapons. For some projects I’d allow the experiment in a controlled environment and require a separate decision before the trained model could leave it.

I still haven’t figured out what to do if the dangerous result is an idea the researcher can remember on the way home.

Please don’t pretend that prohibiting the work on an API will stop people trying. I’d much rather have the Greek company tell an independent inspector exactly what it’s trying to do. For that to make any sense, there has to be a realistic chance of getting a yes.

If a restriction gets in the way of your research, take one real experiment to your elected representative. Show them what you wanted to do, how far you got with an older model and what safeguards you’d accept to finish the job. Ask them to put that option into law.

I want to be able to put *I intend to compete with my supplier* on the application form and still get approved.
