# Save system overview
---
## Functions
```save_state() -> None```\
&nbsp;      *Saves food, water, dirt and happiness counters to file*\
&nbsp;      Called after the main game loop and while loading a minigame\
```load_state() -> None```\
&nbsp;      *Loads saved counters*\
&nbsp;      Only called at the beginning of the main game loop
## File structure
|Offset|Value|Minimal version
|---|---|---|
|0x0|File version|1|
|0x1|Food counter|1|
|0x2|Water counter|1|
|0x3|Dirt counter|1|
|0x4|Happiness counter|1|
