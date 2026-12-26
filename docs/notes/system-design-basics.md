# System Design Basics

Start with requirements and scale before drawing boxes.

- Estimate reads vs writes; they drive caching and database choices.
- Stateless app servers scale horizontally; state belongs in the database or cache.
- Queues smooth spikes for slow work like emails and model inference.
- Name failure modes: what happens when a node, disk, or dependency dies?

Simple designs that meet the numbers beat impressive ones that do not.
