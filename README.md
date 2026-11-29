# Board game market

![Board game pieces: hexagon tiles, cards and patterned tiles](cover.jpg)

**Which mechanics and themes go with better-rated board games once complexity is accounted for, and which
well-rated combinations do few games use yet? Campaigns, end-game bonuses and variable set-ups rate higher than
games of the same complexity. Animal themes with solo play or tableau building, and World War II on hexagon grids,
are rated well and still rare.**

Metis project 3 of 7 · business analysis · pandas, matplotlib, Tableau

## The question

A designer starting a new game chooses its mechanics and its theme. BoardGameGeek's players rate heavier, more
complex games higher, so a fair comparison is between games of the same complexity.

## Data and method

| | |
|---|---|
| Data | 4,018 BoardGameGeek games published from 2000 to 2021, each with at least 500 ratings: a Kaggle dataset from 2021, shared by Macalester College |
| Complexity | the players' complexity rating, from 1 (light) to 5 (heavy) |
| Adjusted rating | a game's real rating minus the rating a linear model expects from its complexity and year |
| Mechanics and themes | the 57 mechanics and 33 themes that at least 60 games use, by average adjusted rating |
| Opportunity map | 715 pairings of a common mechanic and a common theme; small groups are pulled toward zero, so a few lucky games can't top the list |

## Results

![Mechanics at the same complexity](figures/mechanics.png)

- **Complexity sets half the rating.** The lightest games average 6.47 and the heaviest 7.73; complexity and year
  explain 49% of the differences.
- **At the same complexity,** scenario and campaign games rate 0.42 higher, and end-game bonuses, hexagon grids,
  variable set-ups and income about 0.3 higher. Trading, roll-and-move, commodity speculation and
  pick-up-and-deliver rate lower.
- **Worker placement looks strong only because it is heavy:** its games average 7.33, 0.08 below what their
  complexity predicts.
- **Themes matter less than mechanics:** World War II rates 0.29 higher; video games, zombies, industry and pirates
  0.14 to 0.19 lower.
- **The gaps,** pairings that rate well but few games use yet: animal themes with solo play, end-game bonuses,
  variable set-ups or tableau building (10 to 23 games each, Wingspan among them), and World War II on hexagon grids
  (24 games, Memoir '44 among them).

![Mechanic and theme pairings: how many games, how well rated](figures/map.png)

## Files

- [analysis.ipynb](analysis.ipynb): the analysis, with its outputs
- [get_data.py](get_data.py): downloads the data, standard library only
- [slides.pdf](slides.pdf): the presentation
- [figures/](figures): the charts
- [Interactive dashboard](https://public.tableau.com/views/Metis-Project-3-Business-on-BGG/Dashboard4_1) on Tableau
  Public: ratings by mechanic and category

## Run it

```bash
pip install -r requirements.txt
python get_data.py                  # 8 MB into data/
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```

Data: BoardGameGeek, through a Kaggle dataset last updated in 2021, as shared by
[Macalester College](https://mac-stat.github.io/data/boardgamegeeks_codebook.html).

## Metis projects

Seven projects from the Metis Data Science and Machine Learning Bootcamp, 2022:

1. [MTA advertising](https://github.com/Krystkowiakk/Top-10-Stations-for-MTA-Advertising): exploratory data analysis
2. [IMDb TV ratings](https://github.com/Krystkowiakk/IMDB-TV-Rating-Predictor): regression
3. **Board game market**: business analysis and dashboards
4. [Heart disease classification](https://github.com/Krystkowiakk/Heart-Disease-Patients-Classification): classification
5. [Tango lyrics NLP](https://github.com/Krystkowiakk/Argentinian-Tango-Lyrics-Sentiment-Topics-NLP): natural language processing
6. [Plastic or glass](https://github.com/Krystkowiakk/Plastic-or-Glass---Image-Classification-with-Deep-Learning): deep learning
7. [Heart disease web app](https://github.com/Krystkowiakk/Heart-Disease-Patients-Classification-with-a-Web-App): data engineering and a web app
