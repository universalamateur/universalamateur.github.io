---
title: "Where I Put Applied AI Engineering"
date: 2026-11-25
draft: true
tags: ["AI", "applied AI", "deployment", "enterprise"]
summary: "I have been thinking about how the work is divided between the people who make AI and the people who put it to use with customers."
showtoc: false
---

I liked the [Forward Deployed Engineer roadmap](https://roadmap.sh/forward-deployed-engineer) enough that I started thinking about what I would put on one for Applied AI Engineering. I got stuck before the first box. I could list the things I want to get better at, but I had a harder time saying which part of the work I thought was mine.

[In May I wrote about the Manager of Agents](https://universalamateur.gitlab.io/post/the-manager-of-agents/), which was how I thought about the engineer composing models, tools, and a harness into something a person could use. A few days later [I added the Agent Platform Engineer](https://universalamateur.gitlab.io/post/renting-your-own-accountability/), the person responsible for the shared machinery those systems run on. I still find that distinction useful. Both pieces looked at the work from inside an engineering team. Most of my own experience of the work has been closer to the customer. From there the boundaries look a little different.

## Research and Deploy

When I look at a frontier lab, the split that helps me think is Research and Deploy. Research works on what the models can do, how they behave, and where the limits are. Deploy starts with a customer and a job that needs doing. The team has to see how people do it today, work out what the available models can handle, and get from there to something the customer is willing to run. I use Deploy in that customer-facing sense here.

There is Product and Platform work in between. Someone has to turn a capability into an API or a product, operate the infrastructure, and decide what can be supported across customers. What I find interesting is what travels back in the other direction. In [OpenAI's account of a voice deployment](https://openai.com/index/forward-deployed-engineering-means/), the team had a customer-service workflow whose evals exposed problems with function calling and instruction following. Research worked on those capabilities while the field team kept testing new model versions against the workflow. The customer and the field engineers had done enough work to give Research a problem it could actually investigate.

## Product and GTM

At a software company selling AI functionality, I would start with Product and GTM. Product and Engineering own what goes into the software and what the company can support for many customers. GTM works with individual customers to find where it fits, make the commercial case, and get it into use. Deployment work can sit in GTM, in a separate delivery team, or with a partner.

For example, a vendor can sell a service agent with a ticketing workflow and a set of actions already in the product. [Salesforce Agentforce is one public example of that starting point](https://www.salesforce.com/agentforce/). The customer's queue, policies, and exceptions still determine how the workflow should run. A lab selling access to its models may start further back and help build the application around the model. Frontier labs also sell packaged software, and software vendors sometimes send engineers in to build alongside a customer. I think the useful question is how much of the workflow is already in the product and how much still has to be built in the engagement.

That also changes who I take a problem to. A common customer request for a configurable approval step belongs with Product. A model that still makes the wrong tool choice when it has the right context and a well-defined set of actions might give a lab's Research team something to investigate. In either case, the field engineer has to come back with a way to reproduce what happened.

## The roles I see around a deployment

I would start with the responsibilities below. In a small team I can imagine one person doing several of these in the same week. The AI knowledge follows the decisions the person is expected to make.

| Role | What I would expect them to own | What they need to know about AI |
| --- | --- | --- |
| Account Executive or Account Director | The commercial commitment and the customer sponsor's reason to invest. | Know what the product can do today and where a promise needs testing. At a lab, know which parts of the offer depend on model behavior that the team still needs to establish. |
| Solutions Architect or Sales Engineer | Technical fit and a credible design for the customer. | At a software vendor, know the product's data model, configuration, integrations, and permissions. At a lab, also know enough about models, context, retrieval, and tools to choose an architecture and define what a proof of value should test. |
| Applied AI Engineer | The behavior of the workflow and the evidence for deploying it. | Be able to build and debug the critical part, design evals, and explain failures and trade-offs. At a software vendor that often means working through product and integration limits. At a lab it can also mean comparing models and isolating failures that belong with Research. |
| Forward Deployed Engineer | The engineering delivery of an embedded engagement, through rollout and handoff. | Know the customer systems, data, permissions, and operational constraints well enough to ship the integration. A lab engagement can also require building the application and its evals around the model. |
| Deployment Lead | The scope, sequencing, and launch decision across the teams involved. | Understand what can be committed to, what a pilot needs to prove, and how long a model or integration question can stay open before it changes the plan. |
| Customer Success or Adoption Lead | Whether people keep using the workflow and get value from it. | Understand where the AI changes the user's job, how to notice when people work around it, and how a model or product change can disrupt a workflow they have learned. |
| Agent Platform Engineer | The shared runtime and controls other teams build and operate through. | Know identity, isolation, traces, eval infrastructure, and cost controls. At a lab, also know what changes across models and what can be made consistent across deployments. |
| Customer engineering or implementation partner | The code and operation the engagement assigns to them. | Know the local workflow and systems well enough to run, test, and change the integration. If the deployment depends directly on a model API, be able to check what happens when the application or model changes. |

Applied AI Engineer and Forward Deployed Engineer still overlap on this map. I use the first to describe the engineering work and the second to describe an assignment where an engineer embeds with the customer and carries the delivery. I can see both applying to the same person. The public job descriptions leave room for that too. [OpenAI's enterprise Applied AI role](https://openai.com/careers/applied-ai-engineer-enterprise-san-francisco/) includes building and deploying. In [one Anthropic Applied AI role](https://job-boards.greenhouse.io/anthropic/jobs/5390754008) the engineer stays with the technical work while an integration partner leads the build. [Anthropic's FDE description](https://job-boards.greenhouse.io/anthropic/jobs/5391016008-9) puts the engineer in the customer's systems building the production application.

## Where I put my own role

The part I want to own is figuring out whether the AI can do a particular job well enough for somebody to rely on it. I want to talk to the people who do the job, build enough of the proposed workflow to test the difficult parts, and know how to explain what happened when it went wrong. I would still call that Applied AI Engineering if a partner wrote most of the production integration. I would expect to have written and debugged enough of the system myself to stand behind the recommendation.

A refund request is a small example. The draft answer can read well while citing an outdated policy. To find the problem, I need to see what the system retrieved and what the model did with it. If the current policy was missing from the evidence, I have a retrieval or integration problem. If the model saw both versions and kept choosing the old one, I have a different problem. And if the support team was already spending more time deciding who can approve a refund than writing replies, I may have picked the wrong part of the workflow. That last possibility is one reason I want the engineering conversation to start while the use case is still being formed.

When it is time to deploy, I want to be able to show the cases we tried, what we learned, and where I would keep a human in the workflow. The customer's workflow owner still has to decide what they can live with. Whoever will run the system should be able to rerun the evals and use the traces to investigate a failure when I am gone. I came to that distinction when I was writing about platform engineering, and I think it matters just as much for the work out in the field.

This is roughly where my thinking is at the moment. I want the roadmap to start with a workflow and an example of what good looks like. From there I can work out what someone needs to learn to build it, measure it, and leave it in a state another engineer can take over. I am still working out how much of that handoff belongs to Applied AI Engineering and how much belongs to the person carrying the deployment. On the engagements where both are my job, I find it useful to remember that they are two different things to get right.
