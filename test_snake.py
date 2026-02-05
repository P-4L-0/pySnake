import pytest
from unittest.mock import MagicMock, patch
from snake import SnakeGame, WIDTH, HEIGHT, BLOCK_SIZE

@pytest.fixture
def game():
    with patch('pygame.display.set_mode'), \
         patch('pygame.display.set_caption'), \
         patch('pygame.font.SysFont'), \
         patch('pygame.init'):
        sg = SnakeGame()
        sg.reset()
        return sg

def test_initial_state(game):
    assert game.score == 0
    assert len(game.snake) == 3
    assert game.direction == 'RIGHT'

def test_move_right(game):
    initial_head = list(game.head)
    game._move('RIGHT')
    assert game.head == [initial_head[0] + BLOCK_SIZE, initial_head[1]]

def test_move_up(game):
    initial_head = list(game.head)
    game._move('UP')
    assert game.head == [initial_head[0], initial_head[1] - BLOCK_SIZE]

def test_wall_collision(game):
    game.head = [-BLOCK_SIZE, 0] # Outside left
    assert game._is_collision() is True
    
    game.head = [WIDTH, 0] # Outside right
    assert game._is_collision() is True

def test_self_collision(game):
    # Manually set snake body to collide
    game.head = [100, 100]
    game.snake = [[100, 100], [120, 100], [120, 120], [100, 120], [100, 100]]
    assert game._is_collision() is True

def test_eat_food_logic(game):
    game.food = [game.head[0] + BLOCK_SIZE, game.head[1]]
    initial_score = game.score
    
    # Mock pygame events to avoid side effects in play_step
    with patch('pygame.event.get', return_value=[]), \
         patch.object(game, '_update_ui'), \
         patch.object(game, 'clock') as mock_clock:
        game.play_step()
        
    assert game.score == initial_score + 1

def test_score_persistence(game, tmp_path):
    # Use a temporary file for testing scores
    with patch('builtins.open', create=True) as mock_open:
        game.high_score = 100
        game.last_score = 50
        game._save_scores()
        mock_open.assert_called_with('scores.txt', 'w')
