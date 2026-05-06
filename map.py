
"""
大富翁遊戲地圖模組
8x8地圖，共28個房產地塊 (包含4個角落特殊地塊)
房產以國家命名，包含台灣
"""


class Property:
    """房產類"""
    def __init__(self, position, name, property_type, base_price=0):
        self.position = position  # 地圖位置 (0-27)
        self.name = name  # 房產名稱 (國家)
        self.property_type = property_type  # "country" 或 "special"
        self.base_price = base_price  # 基礎價格
        self.owner = None  # 擁有者 (玩家物件)
        self.level = 0  # 房產等級 (0=未購買, 1-5=升級等級)
    
    def __repr__(self):
        owner_name = self.owner.name if self.owner else "未售出"
        return f"[{self.position}] {self.name} (等級:{self.level}, 擁有者:{owner_name})"
    
    def get_price(self):
        """獲取房產當前價格 (依等級調整)"""
        if self.level == 0:
            return self.base_price
        return self.base_price * (1 + self.level * 0.5)
    
    def get_rent(self):
        """獲取租金 (依等級調整)"""
        base_rent = self.base_price * 0.1
        return base_rent * (1 + self.level)


class GameMap:
    """遊戲地圖類 - 8x8格子，28個房產"""
    
    def __init__(self):
        self.properties = self._initialize_map()
        self.rows = 8
        self.cols = 8
    
    def _initialize_map(self):
        """初始化地圖 - 28個房產地塊 (包含4個角落)"""
        properties = {}
        
        # 房產列表 (位置, 名稱, 類型, 基礎價格)
        property_list = [
            # 角落特殊地塊 (位置: 0, 7, 28-1=27, 21)
            (0, "起點", "special", 0),
            
            # 下排 (位置 1-6): 台灣 + 亞洲國家
            (1, "台灣", "country", 60),
            (2, "日本", "country", 60),
            (3, "南韓", "country", 80),
            (4, "新加坡", "country", 100),
            (5, "泰國", "country", 100),
            (6, "馬來西亞", "country", 120),
            
            # 右上角
            (7, "監獄", "special", 0),
            
            # 右排 (位置 8-13): 歐洲國家
            (8, "法國", "country", 140),
            (9, "德國", "country", 140),
            (10, "義大利", "country", 160),
            (11, "西班牙", "country", 160),
            (12, "葡萄牙", "country", 180),
            (13, "英國", "country", 200),
            
            # 上排 (位置 14-20): 北美 + 大洋洲
            (14, "加拿大", "country", 220),
            (15, "美國", "country", 240),
            (16, "墨西哥", "country", 260),
            (17, "澳洲", "country", 280),
            (18, "紐西蘭", "country", 300),
            (19, "斐濟", "country", 320),
            (20, "薩摩亞", "country", 350),
            
            # 左上角
            (21, "免費停車", "special", 0),
            
            # 左排 (位置 22-26): 非洲 + 南美
            (22, "南非", "country", 380),
            (23, "奈及利亞", "country", 400),
            (24, "巴西", "country", 420),
            (25, "阿根廷", "country", 440),
            (26, "智利", "country", 460),
        ]
        
        for pos, name, prop_type, price in property_list:
             properties[pos] = Property(pos, name, prop_type, price)
         
        return properties
     
def get_property(self, position):
         """根據位置獲取房產"""
         return self.properties.get(position)
     
def get_all_properties(self):
         """獲取所有房產"""
         return list(self.properties.values())
     
def get_purchasable_properties(self):
         """獲取所有可購買的房產 (country類型)"""
         return [p for p in self.properties.values() if p.property_type == "country"]
     
def get_player_properties(self, player):
         """獲取玩家擁有的所有房產"""
         return [p for p in self.properties.values() if p.owner == player]
     
def get_map_visualization(self):
         """獲取地圖可視化表示"""
         # 8x8地圖布局
         layout = [
             "0-1-2-3-4-5-6-7",
             "|           |",
             "26          8",
             "|           |",
             "25          9",
             "|           |",
             "24          10",
             "|           |",
             "23          11",
             "|           |",
             "22          12",
             "|           |",
             "21-20-19-18-17-16-15-14-13"
         ]
         return "\n".join(layout)
    
def print_map_status(self):
        """打印地圖狀態"""
        print("\n" + "="*60)
        print("🗺️  遊戲地圖狀態")
        print("="*60)
        
        # 按位置分組顯示
        for i, prop in sorted(self.properties.items()):
            owner_info = f"👤 {prop.owner.name}" if prop.owner else "❌ 未售出"
            level_info = f"等級:{prop.level}" if prop.level > 0 else ""
            print(f"[{i:2d}] {prop.name:12} | {owner_info:15} | {level_info}")
        
        print("="*60 + "\n")


# 使用示例
if __name__ == "__main__":
    game_map = GameMap()
    
    print("🗺️  遊戲地圖可視化:")
    print(game_map.get_map_visualization())
    
    print("\n📍 地圖中的所有房產:")
    game_map.print_map_status()
    
    print(f"\n📊 地圖統計:")
    print(f"總地塊數: {len(game_map.properties)}")
    print(f"可購買房產數: {len(game_map.get_purchasable_properties())}")
