---
title: "Who Gets to Build the Next Model?"
date: 2026-12-22
draft: false
canonicalURL: "https://universalamateur.gitlab.io/post/who-gets-to-build-the-next-model/"
tags: ["AI", "distillation", "governance", "competition"]
summary: "I’d require frontier AI labs to sell research and distillation access to their direct competitors. I’m less sure how much of their research bill I should pay."
images: ["/images/eisenhower-atoms-for-peace-1953.jpg"]
locale: "en_US"
showtoc: false
---

In April I wrote about a thought experiment I’d been running on a hike above Glyfada. I tried to figure out [what a company would do with the best AI model in the world if it decided against selling it](/post/what-if-the-best-ai-model-isnt-for-sale/). I spent most of that article on consultants.

I missed a fairly obvious customer. Your competitor.

*I work for OpenAI as an Applied AI Engineer. These are my personal views. I’d apply everything I’m proposing here to my employer.*

On 18 December, [Anthropic’s Sam McCandlish announced](https://www.anthropic.com/news/expanding-safeguards-ai-research) restrictions on using Claude to research how to train large language models. I’ve been following [the people posting their subscription cancellations under #DeClaude](https://officechai.com/ai/declaude-anthropic/). Reading through the list of things Anthropic would block, I got stuck on one word. Tokenizers.

Say I run a small Greek company and want to train a language model from scratch. A tokenizer splits the text into pieces called tokens. In the first stage of training, pretraining, I teach the model to predict the next token.

The [Llama-Krikri team](https://aclanthology.org/2025.findings-emnlp.268.pdf#page=4) compared their tokenizer with the one in Llama 3.1 8B. On the same Greek text they averaged 1.65 tokens per word instead of 2.73. That’s about 40% fewer tokens with a larger vocabulary. Would I get an equally good model for less money? I’d have to train it both ways and find out.

I’d like Claude to help me design that experiment. The restriction applies even to a model as small as mine.

On 21 December [Anthropic released Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). It says that in the Claude apps, if an automated check flags my request, Opus 5.5 takes over and I get a notice. API developers can opt in to the fallback. Sonnet 5.6 has no such check.

Anthropic says it also trained both models to limit their improvement at this sort of work. Its internal research models are exempt from these particular restrictions.

If I can use my best model to help me build its successor and you have to use my previous model for the same job, how many generations before you can no longer catch up?

## The part I’d happily put at the back of the queue

I’d make it a legal requirement for frontier labs to offer two APIs to accredited researchers, including direct commercial competitors. Yes, I’d require OpenAI to sell that access to Anthropic. And vice versa.

With the **research API** I could get help designing the experiment, writing the code and figuring out why the results look odd. I’ll rent my own GPUs. Once your researchers can use a model for that work, I’d expect my approved team to be able to use it too.

I want to fit as much code into one request as your team can and have the same tools to run it. If your team can get a million replies overnight and the rate limit you’ve sold me stretches them over a month, what exactly have I bought?

Now I want a model my customers can run locally to answer questions in Greek. I have the questions. I pay to have a much more capable model answer them. I check the answers and use the good ones to train mine. That’s one form of **distillation**.

I’d need the **distillation API** and a licence to do that. That includes giving your model two answers and training mine on its preference. I could throw away every word your model wrote and still have used it to train a competitor.

[Anthropic describes distillation](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) as a legitimate technique in its account of large-scale extraction through fraudulent accounts. Its [commercial terms, section D.4](https://www.anthropic.com/legal/commercial-terms), restrict using the service to build competing products, including training competing models, without express approval.

[OpenAI’s usage policies](https://openai.com/policies/usage-policies/) prohibit using its models or outputs to supply training data or feedback, including rankings, for alternatives to its models or services, unless the [applicable agreement](https://openai.com/policies/services-agreement/) expressly allows it.

You can keep your model weights. For a batch of a million answers in Greek I’m quite happy to go to the back of the queue. Run it at three in the morning. Give me a delivery date and pay for the extra capacity to finish the job if you miss it. I’d quite like an answer to my debugging question while I’m still sitting at the keyboard.

I made that sound fairly simple [on LinkedIn](https://www.linkedin.com/posts/falko-sieverding-universalamateur_declaude-share-7540770573279485952-vVDU/). Try writing the invoice.

## Who pays for the experiments that failed?

Having paid for all the experiments that went nowhere, you finally have a model worth selling. Along comes Falko, waits until he knows which model works, pays for a couple of nights of generating answers and sells his model to some of your Greek customers. Even at a very healthy margin on those two nights, why would you finance the next round of experiments? I now have every incentive to wait for you to do it again.

In [Verizon v. Trinko](https://www.law.cornell.edu/supct/html/02-682.ZO.html) the US Supreme Court raised precisely that objection to compulsory sharing. Congress had imposed specific obligations on telecoms providers to give competitors access. The Court rejected the antitrust claim against Verizon over the way it provided that access. I’d want legislators to write the obligation for AI explicitly.

And before anybody, myself included, gets too enthusiastic about Bell Labs, the 1956 consent decree required Bell to license its existing patents royalty-free. [Martin Watzinger and his co-authors](https://www.aeaweb.org/articles?id=10.1257/pol.20190086) found a lasting increase in follow-on innovation only **outside** telecommunications.

With a licence to use a patent I still have to build the thing myself. I’m asking you to keep a service running for me.

Say you bill me €10,000 for the million answers. I’ve made up the figures. €2,000 to run the job, €6,000 towards developing the model and €2,000 profit. I still have to pay people to weed out the rubbish, train and test my model and support it on my customers’ hardware.

Publish how you calculated each amount and let an independent auditor check your books. Before I pay my €6,000 I’d like to see how much you’ve already recovered through ordinary sales and what share you allocated to your own use.

Say I’m your first distillation customer. Divide the outstanding development cost by the number of distillation customers you have today and I might as well give up. Divide it by the number you hope to have in five years and you carry the risk. And if you reserve capacity for the other customers and they never turn up, who pays for that?

I don’t know what a fair price is. I’d have governments buy allocations for universities, independent researchers and smaller companies. I’d also like to know how much of the public research budget I’ve just diverted to the very companies whose head start I’m complaining about.

I still want to compel access. I can [read the paper describing the Transformer](https://arxiv.org/abs/1706.03762) and build on the work the authors published. A great deal of what made the frontier labs possible came from people sharing their research. If a handful of companies can now decide how fast their competitors get to do research, that’s reason enough for me to regulate.

[METR ran a small experiment](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/) in which developers got either Fable 5 or Opus 4.6 to help them speed up a fine-tuning script. The differences looked substantial. Neither of the two main results was statistically significant.

I’d try a series of unpublished problems with three equally experienced teams. Give one the research API, another the fallback in Claude (Opus 5.5) and the third the best open-weight model it can download and run. Swap tools for each new problem. Agree on a quality target and compare time and cost, including salaries, API bills, compute and failed runs.

The Llama-Krikri team used Gemma 2 to generate a dataset of questions and answers totalling 189 million tokens. What would I gain by paying for the distillation API?

I’d give my Greek company the same budget twice, once with a licensed frontier model as the teacher and once with the best open-weight teacher we can afford. Have Greek speakers judge the answers blind on questions we kept out of training. I might happily pay for the research API and save myself the distillation fee.

## Who gets to read my logs?

In [Renting Your Own Accountability](/post/renting-your-own-accountability/) I worried about having to ask my supplier for the evidence I owe an auditor. In this case the evidence might include every unpublished idea I’ve tried, down to the ones I’ve already figured out don’t work. Imagine how much time I could save a competitor by handing over that list.

I’d verify each applicant, log requests and replies on both APIs and put the encrypted logs in independent custody. Record every inspection and set a deadline for deletion.

That still leaves my supplier processing my prompts. I’d want an auditor to check who can see live requests, what ends up in caches and debugging traces and when it gets deleted. Your research department has no business reading any of it.

{{< figure src="/images/eisenhower-atoms-for-peace-1953.jpg" width="1280" alt="Dwight D. Eisenhower speaks at a lectern beneath the UN emblem, facing rows of delegates in the General Assembly hall." caption="UN General Assembly, 8 December 1953. [Preisdent Eisenhower delivers Atoms for Peace proposal](https://www.flickr.com/photos/nrcgov/14678902765/) (original title). U.S. Nuclear Regulatory Commission, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Photograph unchanged." >}}

What I like about Eisenhower’s [Atoms for Peace speech](https://www.iaea.org/about/history/atoms-for-peace-speech) is the job he wanted to give an international agency. Having asked governments to contribute some of their nuclear material, he wanted the agency to work out how to put it to peaceful use, including generating electricity where it was scarce.

Read [Articles II, III and XII of the IAEA Statute](https://www.iaea.org/about/statute). Helping countries do peaceful research is part of the job. So is guarding against military use of the assistance the agency provides. Its inspection powers depend on the projects and agreements it oversees. It has no general authority to walk into any laboratory in the world and stop the work.

I’d want a new international AI agency to accredit applicants and assess the risks of their projects. Its inspectors should be able to sample prompts and answers without advance notice, both at my little Greek company and inside the frontier lab doing equivalent work.

Give me a receipt with the model used and timestamps for request and reply. If I’ve spent a month waiting, that’s what I’d take to my elected representative. I want a legal right to have an inspector compare my receipts with yours.

[Anthropic says it gave six people from METR](https://www.anthropic.com/news/an-update-on-independent-evaluators) roughly the same access to internal tools as its own risk assessment teams, with exclusions including customer data. I’d go further. Governments would have to enforce the agency’s order to stop a dangerous project, including one they’d financed themselves.

I’d give the major powers permanent seats on the governing board. No country gets a veto. I have no idea how you get both the US and China to sign that agreement.

I’d want an independent tribunal to hear appeals against refusals. And if getting accredited takes a year and a legal department, I’ve just written a regulation that my employer can afford and the little Greek company can’t.

## The experiment that works

[Anthropic’s Project Glasswing](https://www.anthropic.com/glasswing) gave selected organisations access to Mythos Preview for defensive security work. [OpenAI piloted Trusted Access for Cyber](https://openai.com/index/trusted-access-for-cyber/) for verified defenders. Assume we know exactly who’s in a university research group and what they’re working on.

McCandlish makes a point about how quickly a discovery can spread. Suppose our university group figures out how to train an equally capable model with half the compute and publishes the paper over breakfast. By the afternoon, groups that couldn’t afford to train that model yesterday might be able to afford it. Good luck taking that paper back.

This is where I think McCandlish has the better argument. Anthropic can keep a discovery to itself while it tests the consequences. Even if you can’t prevent a discovery, delaying it by six months might buy you six months to prepare for it.

What I struggle with is who gets to spend those six months doing research and who gets to spend them waiting.

Anthropic has tried a 14-day wait for some of its own research and [supports mandatory delays for all frontier developers](https://www.anthropic.com/news/expanding-safeguards-ai-research), itself included. Have a look at [Example 28 of its published rules for that trial](https://assets.claude.com/cc7421e93110db606b0674a071fc50a947456496.pdf#page=11). Even during the wait, Anthropic allowed its own researchers to distil into less advanced models.

I’d refuse a project up front if it materially increased the risk of someone developing biological or nuclear weapons. For some projects I’d allow the experiment in a controlled environment and require a separate decision before the trained model or the paper could leave it.

I still haven’t figured out what to do if the dangerous result is an idea the researcher can remember on the way home.

I do know what I’d put on the application form.

*I intend to compete with my supplier.*

I expect that application to have a reasonable chance of being approved.
