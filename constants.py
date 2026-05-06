# 遊戲常量定義

# 玩家相關
INITIAL_MONEY = 200  # 初始資金
MAX_PLAYERS = 4  # 最大玩家數
PLAYER_NAMES = ['P1', 'P2', 'P3', 'P4']  # 玩家名稱

# 資金相關
BANKRUPTCY_THRESHOLD = 0  # 破產判定：資金 <= 0
PROPERTY_SELL_RATIO = 0.5  # 房產變賣比例：原本的一半
REVIVAL_REWARD = 30  # 復活機制答對獎勵 GP

# 遊戲狀態
GAME_STATE_INIT = 'init'
GAME_STATE_PLAYING = 'playing'
GAME_STATE_END = 'end'

# 玩家狀態
PLAYER_STATE_ACTIVE = 'active'
PLAYER_STATE_BANKRUPT = 'bankrupt'
PLAYER_STATE_REVIVAL = 'revival'  # 復活機制中

# 地圖相關
MAP_SIZE = 40  # 地圖格子總數
