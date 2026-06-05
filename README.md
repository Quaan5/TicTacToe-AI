# TicTacToe-AI
A Tic Tac Toe game where you can either play with your friend or against an AI

Keys you can use to play this:
- Press g to change game mode (from against your friend to against an AI and vice versa)
- Press r to reset the game after the game ended.
- Press 0 to change the level of the AI to 0
- Press 1 to change the level of AI to 1

AI at level 0: will make random decisions on the board, will not know how to block or score.
AI at level 1: use Minimax algorithm, will make the most optimal decision, knows how to block.

How Minimax works in this:
- Constantly switch players to visualize the next move of the opponent, then make a move that will produce the least/ most points (base on the player)
- Simply a recursive function on a 3x3 board. 
