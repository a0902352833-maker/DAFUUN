
"""
玩家類 - 管理玩家資金、房產、狀態
"""
from constants import INITIAL_MONEY, PLAYER_STATE_ACTIVE, PLAYER_STATE_BANKRUPT


class Player:
    """玩家類"""
    
    def __init__(self, player_id, name):
        """
        初始化玩家
        
        Args:
            player_id (int): 玩家ID (0-3)
            name (str): 玩家名稱 (P1-P4)
        """
        self.player_id = player_id
        self.name = name
        self.money = INITIAL_MONEY  # 初始資金 200
        self.properties = []  # 玩家擁有的房產列表 [{'property_id': 1, 'price': 100}, ...]
        self.position = 0  # 玩家在地圖上的位置
        self.state = PLAYER_STATE_ACTIVE  # 玩家狀態
    
    def add_money(self, amount):
        """
        增加資金
        
        Args:
            amount (int): 增加的金額
        """
        self.money += amount
    
    def deduct_money(self, amount):
        """
        扣除資金
        
        Args:
            amount (int): 扣除的金額
            
        Returns:
            bool: 是否成功扣除
        """
        if self.money >= amount:
            self.money -= amount
            return True
        return False
    
    def is_bankrupt(self):
        """
        判斷玩家是否破產 (資金 <= 0)
        
        Returns:
            bool: 是否破產
        """
        return self.money <= 0
    
    def buy_property(self, property_id, price):
        """
        購買房產
        
        Args:
            property_id (int): 房產ID
            price (int): 房產價格
            
        Returns:
            bool: 是否購買成功
        """
        if self.money >= price:
            self.money -= price
            self.properties.append({
                'property_id': property_id,
                'price': price
            })
            return True
        return False
    
    def sell_property(self, property_id):
        """
        變賣房產 (獲得原價的50%)
        
        Args:
            property_id (int): 要變賣的房產ID
            
        Returns:
            dict or None: 變賣成功返回房產信息，失敗返回None
        """
        for i, prop in enumerate(self.properties):
            if prop['property_id'] == property_id:
                #房產變賣獲得原價的一半
                sell_price = int(prop['price'] * 0.5)
                self.money += sell_price
                return self.properties.pop(i)
        return None
    
    def sell_all_properties(self):
        """
        變賣所有房產 (獲得原價的50%)
        
        Returns:
            int: 變賣獲得的總金額
        """
        total_money = 0
        while self.properties:
            prop = self.properties.pop(0)
            sell_price = int(prop['price'] * 0.5)
            self.money += sell_price
            total_money += sell_price
        return total_money
    
    def has_properties(self):
        """
        檢查玩家是否還有房產
        
        Returns:
            bool: 是否有房產
        """
        return len(self.properties) > 0
     
    def get_property_count(self):
        """
        獲取玩家擁有的房產數量
        
        Returns:
        int: 房產數量
        """
        return len(self.properties)
 
    def set_state(self, state):
        """
        設置玩家狀態
        
        Args:
            state (str): 玩家狀態
        """
        self.state = state
    
    def get_info(self):
        """
        獲取玩家信息
        
        Returns:
            dict: 玩家信息
        """
        return {
            'player_id': self.player_id,
            'name': self.name,
            'money': self.money,
            'properties_count': self.get_property_count(),
            'position': self.position,
            'state': self.state,
            'is_bankrupt': self.is_bankrupt()
        }
    
    def __str__(self):
        return f"{self.name} - 資金: {self.money} GP, 房產: {self.get_property_count()}個, 狀態: {self.state}"
