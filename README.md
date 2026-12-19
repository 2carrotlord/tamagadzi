# Minigame menu overview
---
## Directory structure
```
└── minigames/
    └── <minigame_name>/
        ├── .gamename
        └── main.py
```
```main.py``` - *Required*. MUST contain function ```main(**kwargs)```, which is called upon opening the minigame. If the ```main()``` function returns ```True```, Happiness counter will be increased.\
```.gamename``` - *Optional*. Contains the display name for minigame menu. If not provided, capitalized directory name will be used.
## Functions
```play_minigame() -> None```\
&nbsp;      *Opens minigame menu*\
&nbsp;      Handler for *MINIHRY* button in the main game

```main(**kwargs) -> bool```\
&nbsp;      Entry point for minigames\
&nbsp;      In every *main.py* script
### Arguments for ```main()```
|Name|Value|
|---|---|
|```rootdir```|Directory containing the main game script|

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
|Offset|Value|Type|Minimal version
|---|---|---|---|
|0x0|File version|byte|1|
|0x1|Food counter|byte|1|
|0x2|Water counter|byte|1|
|0x3|Dirt counter|byte|1|
|0x4|Happiness counter|byte|1|
