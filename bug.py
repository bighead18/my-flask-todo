import random

def start_game():
    target_number = random.randint(1, 100)
    
    # --- 新增：设置最大机会和当前尝试次数 ---
    max_attempts = 5 
    attempts = 0
    
    print("【炸弹危机模式】")
    print(f"你有 {max_attempts} 次机会猜中 1 到 100 之间的数字，否则炸弹就会爆炸！")

    while attempts < max_attempts:
        try:
            # 剩余机会提示
            print(f"\n--- 你还剩 {max_attempts - attempts} 次机会 ---")
            guess = int(input("请输入数字: "))
            attempts += 1
            
            if guess < target_number:
                print("太小了！")
            elif guess > target_number:
                print("太大了！")
            else:
                print(f"呼... 拆弹成功！数字确实是 {target_number}。你拯救了城市！")
                return # 成功后直接结束函数
                
        except ValueError:
            print("请输入数字，不要乱打字，时间紧迫！")

    # --- 如果循环正常结束（次数用完），执行这里 ---
    print("\n轰！！！时间到，炸弹爆炸了！")
    print(f"正确答案其实是: {target_number}")

start_game()