# ⚽ Soccer Player Performance Tracker

A command-line application for recording and analyzing the performance of soccer players. Users can input data for multiple players, including goals scored in each match, view a summary table, and then look up a detailed match-by-match goal record for any player.

## Features

* **Detailed Player Entry**: Record a player's name, number of matches, and the specific number of goals scored in each individual match.
* **Automatic Goal Summation**: The total number of goals is calculated and stored for each player.
* **Formatted Summary Table**: Displays a clean, aligned table of all players and their overall performance data.
* **Individual Performance Lookup**: After the summary is displayed, users can query the detailed goal record for any player by their code (index).

## How to Use

1.  Ensure you have Python installed.
2.  Save the code as a `.py` file (e.g., `soccer_player.py`).
3.  Run the script from your terminal:
    ```sh
    python soccer_player.py
    ```
4.  **Phase 1: Data Entry**: Enter the name, number of matches, and goals for each match. When asked to `Continue?`, enter `y` to add another player or `n` to finish.
5.  **Phase 2: Summary**: A summary table of all players will be displayed.
6.  **Phase 3: Lookup**: You can then enter a player's code (their number from the table) to see their match-by-match performance. Enter `999` to exit the program.

### Example Session

```sh
> python soccer_player.py
------Soccer Player performance------
Player name:
Ronaldo
Matches played:
2
How many goals were scored in match 1?3
How many goals were scored in match 2?1
Continue? [y/n]y
Player name:
Messi
Matches played:
3
How many goals were scored in match 1?2
How many goals were scored in match 2?2
How many goals were scored in match 3?0
Continue? [y/n]n
Finished
----------------------------------------
cod  name           matches        goals          total_goals    
----------------------------------------
  0 Ronaldo        2              [3, 1]         4              
  1 Messi          3              [2, 2, 0]      4              
----------------------------------------
Show data of which player?? (999 to stop) 0
 -- PLAYER DATA Ronaldo:
    In the game 1 scored 3 goals.
    In the game 2 scored 1 goals.
----------------------------------------
Show data of which player?? (999 to stop) 999
<< Come back soon >>
```
