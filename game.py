"""
主遊戲邏輯類 - 管理遊戲流程
"""
from constants import (
    INITIAL_MONEY, MAX_PLAYERS, PLAYER_NAMES, BANKRUPTCY_THRESHOLD,
    PLAYER_STATE_ACTIVE, PLAYER_STATE_BANKRUPT, PLAYER_STATE_REVIVAL,
    REVIVAL_REWARD, GAME_STATE_INIT, GAME_STATE_PLAYING, GAME_STATE_END
)
from player import Player
from map import GameMap
from question import QuestionBank


class MonopolyGame:
    """大富翁遊戲類"""
    
    def __init__(self, num_players=4):
        """
        初始化遊戲
        
        Args:
            num_players (int): 遊戲人數 (1-4人)
        """
        if not (1 <= num_players <= MAX_PLAYERS):
            raise ValueError(f"遊戲人數必須在1-{MAX_PLAYERS}人之間")
        
        self.num_players = num_players
        self.players = []
        self.current_round = 0
        self.current_player_index = 0
        self.game_state = GAME_STATE_INIT
        
        # 初始化遊戲組件
        self.game_map = GameMap()
        self.question_bank = QuestionBank()
        
        # 初始化玩家
        self._initialize_players()
    
    def _initialize_players(self):
        """初始化玩家"""
        for i in range(self.num_players):
            player = Player(i, PLAYER_NAMES[i])
            self.players.append(player)
    
    def start_game(self):
        """
        開始遊戲
        
        Returns:
            dict: 遊戲初始化信息
        """
        self.game_state = GAME_STATE_PLAYING
        return self.get_game_status()
    
    def get_current_player(self):
        """
        獲取當前玩家
        
        Returns:
            Player: 當前玩家對象
        """
        return self.players[self.current_player_index]
    
    def check_bankruptcy(self):
        """
        檢查當前玩家是否破產並處理破產流程
        
        流程:
        1. 判斷資金是否 <= 0
        2. 如果破產，檢查是否有房產
        3. 如有房產，強制變賣所有房產
        4. 變賣後仍未解決，進入復活機制
        5. 如無房產，直接進入復活機制
        
        Returns:
            dict: 破產處理結果
        """
        player = self.get_current_player()
        result = {
            'player': player.name,
            'is_bankrupt': False,
            'properties_sold': False,
            'enter_revival': False,
            'details': {}
        }
        
        # 步驟1: 判斷是否破產
        if player.money <= BANKRUPTCY_THRESHOLD:
            result['is_bankrupt'] = True
            result['details']['money'] = player.money
            
            # 步驟2: 檢查是否有房產
            if player.has_properties():
                # 步驟3: 強制變賣所有房產
                sold_amount = player.sell_all_properties()
                result['properties_sold'] = True
                result['details']['properties_count'] = player.get_property_count() + len(player.properties)
                result['details']['sold_amount'] = sold_amount
                result['details']['money_after_sell'] = player.money
                
                # 步驟4: 變賣後仍檢查是否破產
                if player.money <= BANKRUPTCY_THRESHOLD:
                    result['enter_revival'] = True
                    player.set_state(PLAYER_STATE_REVIVAL)
            else:
                # 步驟5: 無房產直接進入復活機制
                result['enter_revival'] = True
                player.set_state(PLAYER_STATE_REVIVAL)
        
        return result
    
    def enter_revival_mechanism(self):
        """
        進入復活機制 - 玩家需要回答題目
        
        答對: 獲得30 GP
        答錯: 直接淘汰 (破產)
        
        Returns:
            dict: 復活機制信息
        """
        player = self.get_current_player()
        
        # 獲取一道未出現過的題目
        question = self.question_bank.get_random_unused_question()
        
        if question is None:
            # 題庫用完，重置已出現題目
            self.question_bank.reset_used_questions()
            question = self.question_bank.get_random_unused_question()
        
        # 標記題目為已出現
        self.question_bank.mark_question_used(question.question_id)
        
        return {
            'player': player.name,
            'is_in_revival': player.state == PLAYER_STATE_REVIVAL,
            'question': question.get_info()
        }
    
    def process_revival_answer(self, question_id, player_answer):
        """
        處理復活機制答題結果
        
        Args:
            question_id (int): 題目ID
            player_answer (str): 玩家選擇的答案 ('A', 'B', 'C', 'D')
            
        Returns:
            dict: 答題結果
        """
        player = self.get_current_player()
        question = self.question_bank.get_question_by_id(question_id)
        
        result = {
            'player': player.name,
            'question_id': question_id,
            'player_answer': player_answer,
            'correct_answer': question.correct_answer,
            'is_correct': False,
            'player_eliminated': False,
            'message': ''
        }
        
        if player_answer == question.correct_answer:
            # 答對：獲得30 GP
            result['is_correct'] = True
            player.add_money(REVIVAL_REWARD)
            result['message'] = f"{player.name} 答對！獲得 {REVIVAL_REWARD} GP。當前資金: {player.money}"
            player.set_state(PLAYER_STATE_ACTIVE)
        else:
            # 答錯：直接淘汰
            result['is_correct'] = False
            result['player_eliminated'] = True
            result['message'] = f"{player.name} 答錯！直接淘汰出局。"
            player.set_state(PLAYER_STATE_BANKRUPT)
        
        return result
    
    def get_active_players(self):
        """
        獲取仍在遊戲中的玩家
        
        Returns:
            list: 活躍玩家列表
        """
        return [p for p in self.players if p.state != PLAYER_STATE_BANKRUPT]
    
    def next_player(self):
        """
        移動到下一個玩家
        
        Returns:
            Player: 下一個玩家
        """
        self.current_player_index = (self.current_player_index + 1) % self.num_players
        
        # 跳過已淘汰的玩家
        while self.get_current_player().state == PLAYER_STATE_BANKRUPT:
            self.current_player_index = (self.current_player_index + 1) % self.num_players
        
        return self.get_current_player()
    
    def next_round(self):
        """進入下一輪"""
        self.current_round += 1
        self.question_bank.reset_used_questions()  # 重置題庫
        self.next_player()
    
    def check_game_over(self):
        """
        檢查遊戲是否結束 (只剩1個玩家)
        
        Returns:
            bool: 遊戲是否結束
        """
        active_players = self.get_active_players()
        if len(active_players) <= 1:
            self.game_state = GAME_STATE_END
            return True
        return False
    
    def get_game_status(self):
        """
        獲取當前遊戲狀態
        
        Returns:
            dict: 遊戲狀態信息
        """
        active_players = self.get_active_players()
        
        return {
            'game_state': self.game_state,
            'current_round': self.current_round,
            'current_player': self.get_current_player().name,
            'total_players': self.num_players,
            'active_players_count': len(active_players),
            'players': [p.get_info() for p in self.players],
            'active_players': [p.name for p in active_players],
            'question_bank_status': {
                'total': self.question_bank.get_total_questions_count(),
                'used': self.question_bank.get_used_questions_count(),
                'available': self.question_bank.get_available_questions_count()
            }
        }
    
    def get_game_summary(self):
        """
        獲取遊戲總結
        
        Returns:
            dict: 遊戲結果摘要
        """
        active_players = self.get_active_players()
        
        return {
            'game_state': self.game_state,
            'total_rounds': self.current_round,
            'total_players': self.num_players,
            'active_players': len(active_players),
            'players': [p.get_info() for p in self.players],
            'survivors': [p.name for p in active_players]
        }
    
    def __str__(self):
        return f"大富翁遊戲 - 第 {self.current_round} 輪, 當前玩家: {self.get_current_player().name}"

