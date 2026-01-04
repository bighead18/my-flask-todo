import random

def play_round():
    """进行一局游戏，返回获胜者 ('player' 或 'computer')"""
    current_number = 0
    # 随机决定谁先手：0 是玩家，1 是电脑
    turn = random.randint(0, 1)
    print(f"\n--- 新的一局开始！{'玩家' if turn == 0 else '电脑'}先手 ---")

    while current_number < 21:
        if turn == 0:  # 玩家回合
            move = 0
            while move not in [1, 2, 3]:
                try:
                    move = int(input(f"当前 {current_number}，你加多少(1-3)? "))
                except ValueError:
                    print("请输入数字！")
            current_number += move
            print(f"你加到了 {current_number}")
            if current_number >= 21: return "player"
            turn = 1  # 切换到电脑
        else:          # 电脑回合
            print("电脑思考中...")
            # 增加随机化：30% 概率乱走，70% 概率用算法
            if random.random() < 0.3:
                move = random.randint(1, 3)
            else:
                move = (21 - current_number) % 4
                if move == 0: move = random.randint(1, 3)
            
            current_number += move
            print(f"电脑加了 {move}，当前总数 {current_number}")
            if current_number >= 21: return "computer"
            turn = 0  # 切换到玩家

def start_series():
    player_score = 0
    computer_score = 0
    
    while True:
        winner = play_round()
        if winner == "player":
            player_score += 1
            print("⭐ 你赢了这一局！")
        else:
            computer_score += 1
            print("💀 电脑赢了这一局！")
            
        print(f"【当前比分】 玩家 {player_score} : {computer_score} 电脑")
        
        cont = input("想再来一局吗？(y/n): ").lower()
        if cont != 'y':
            print("\n游戏结束，最终战绩如下：")
            print(f"玩家 {player_score} VS 电脑 {computer_score}")
            break

start_series()