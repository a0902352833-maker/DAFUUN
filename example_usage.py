"""
 遊戲使用示例 - 展示如何使用遊戲邏輯類
"""
from game import MonopolyGame

def main():
   """示例主函數"""

print("=" * 60)
print("大富翁遊戲示例")
print("=" * 60)
    
     # 1. 初始化遊戲 (4個玩家)
print("\n【步驟一】初始化遊戲...")
game = MonopolyGame(num_players=4)
print(f"遊戲初始化完成: {game}")
    
     # 2. 顯示遊戲初始狀態
print("\n【步驟二】遊戲初始狀態:")
status = game.get_game_status()
print(f"當前輪數: {status['current_round']}")
print(f"總玩家數: {status['total_players']}")
print(f"活躍玩家數: {status['active_players_count']}")
print(f"當前玩家: {status['current_player']}")
     
print("\n玩家信息:")
for player_info in status['players']:
         print(f"  {player_info['name']}: 資金={player_info['money']} GP, "
               f"房產={player_info['properties_count']}個, 狀態={player_info['state']}")
     
     # 3. 啟動遊戲
print("\n【步驟三】啟動遊戲...")
game.start_game()
print(f"遊戲狀態: {game.game_state}")
     
     # 4. 模擬遊戲流程示例
print("\n【步驟四】模擬遊戲流程...")
print("\n--- 第1輪玩家回合 ---")
    
current_player = game.get_current_player()
print(f"當前玩家: {current_player.name}")
print(f"初始資金: {current_player.money} GP")
    
    # 模擬破產檢查
print("\n【破產檢查】")
    
    # 測試情景1: 玩家破產
print("\n情景1: 玩家破產 (沒有房產)")
test_player_1 = game.players[0]
test_player_1.money = 0  # 模擬破產
    
bankruptcy_result = game.check_bankruptcy()
print(f"檢查結果: {bankruptcy_result}")
    
if bankruptcy_result['enter_revival']:
        print(f"\n進入復活機制...")
        revival_info = game.enter_revival_mechanism()
        print(f"玩家 {revival_info['player']} 需要回答題目:")
        print(f"題目: {revival_info['question']['content']}")
        print(f"選項: {revival_info['question']['options']}")
        print(f"正確答案: {revival_info['question']['correct_answer']}")
        
        # 模擬答題
        print(f"\n模擬: {test_player_1.name} 答對了")
        answer_result = game.process_revival_answer(
            revival_info['question']['question_id'],
            revival_info['question']['correct_answer']
        )
        print(f"答題結果: {answer_result['message']}")
        print(f"現在資金: {test_player_1.money} GP")
    
    # 測試情景2: 玩家有房產時破產
print("\n" + "=" * 60)
print("情景2: 玩家有房產時破產")
test_player_2 = game.players[1]
test_player_2.money = 0  # 模擬破產
test_player_2.buy_property(1, 100)  # 添加房產
test_player_2.buy_property(2, 80)
    
print(f"{test_player_2.name} 當前狀態:")
print(f"  資金: {test_player_2.money} GP")
print(f"  房產數: {test_player_2.get_property_count()}")
    
    # 重新設置current_player_index
game.current_player_index = 1
    
bankruptcy_result = game.check_bankruptcy()
print(f"\n破產檢查結果:")
print(f"  是否破產: {bankruptcy_result['is_bankrupt']}")
print(f"  房產已變賣: {bankruptcy_result['properties_sold']}")
print(f"  進入復活: {bankruptcy_result['enter_revival']}")
print(f"  詳情: {bankruptcy_result['details']}")
    
    # 5. 顯示題庫信息
print("\n【題庫信息】")
question_bank_info = game.question_bank
print(f"總題目數: {question_bank_info.get_total_questions_count()}")
print(f"本輪已使用: {question_bank_info.get_used_questions_count()}")
print(f"本輪可用: {question_bank_info.get_available_questions_count()}")
    
print("\n題庫示例 (前5題):")
for question in question_bank_info.get_all_questions()[:5]:
        print(f"  題目{question.question_id}: {question.content}")
        print(f"    分類: {question.category}")
        print(f"    正確答案: {question.correct_answer}")
    
    # 6. 顯示最終遊戲狀態
print("\n【最終遊戲狀態】")
final_status = game.get_game_status()
print(f"遊戲狀態: {final_status['game_state']}")
print(f"當前輪數: {final_status['current_round']}")
print(f"\n最後玩家信息:")
for player_info in final_status['players']:
        print(f"  {player_info['name']}: 資金={player_info['money']} GP, "
              f"房產={player_info['properties_count']}個, 狀態={player_info['state']}")
    
print("\n" + "=" * 60)
print("示例完成！")
print("=" * 60)


if __name__ == "__main__":
    main()
#握襙2