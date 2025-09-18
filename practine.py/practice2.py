# convert_basic.py
# 度量衡轉換（陽春版，使用迴圈，不用函式）

while True:  # 迴圈開始，讓使用者可以一直操作，直到選擇退出
    print("=== 度量衡轉換程式 ===")  # 顯示程式標題
    print("1. 公里 ↔ 英里")  # 選項 1：公里與英里互轉
    print("2. 攝氏 → 華氏")  # 選項 2：攝氏轉華氏
    print("3. 公斤 ↔ 磅")  # 選項 3：公斤與磅互轉
    print("4. 結束程式")  # 選項 4：退出程式
    
    choice = input("請輸入選項 (1/2/3/4): ")  # 讀取使用者的選擇
    
    if choice == "1":  # 如果使用者選 1（公里 ↔ 英里）
        sub = input("輸入 K 代表公里轉英里，輸入 M 代表英里轉公里: ").upper()  # 讀取子選項
        if sub == "K":  # 如果選 K：公里轉英里
            km = float(input("請輸入公里數: "))  # 讀取公里數
            mile = km * 0.621371  # 計算公里轉英里
            print(f"{km} 公里 = {mile:.2f} 英里")  # 輸出結果（取小數點後兩位）
        elif sub == "M":  # 如果選 M：英里轉公里
            mile = float(input("請輸入英里數: "))  # 讀取英里數
            km = mile / 0.621371  # 計算英里轉公里
            print(f"{mile} 英里 = {km:.2f} 公里")  # 輸出結果
        else:
            print("輸入錯誤！")  # 如果不是 K 或 M，就提示錯誤

    elif choice == "2":  # 如果使用者選 2（攝氏 → 華氏）
        c = float(input("請輸入攝氏溫度: "))  # 讀取攝氏溫度
        f = (c * 9/5) + 32  # 計算華氏溫度
        print(f"{c} ℃ = {f:.2f} ℉")  # 輸出結果

    elif choice == "3":  # 如果使用者選 3（公斤 ↔ 磅）
        sub = input("輸入 K 代表公斤轉磅，輸入 L 代表磅轉公斤: ").upper()  # 讀取子選項
        if sub == "K":  # 如果選 K：公斤轉磅
            kg = float(input("請輸入公斤數: "))  # 讀取公斤數
            lb = kg * 2.20462  # 計算公斤轉磅
            print(f"{kg} 公斤 = {lb:.2f} 磅")  # 輸出結果
        elif sub == "L":  # 如果選 L：磅轉公斤
            lb = float(input("請輸入磅數: "))  # 讀取磅數
            kg = lb / 2.20462  # 計算磅轉公斤
            print(f"{lb} 磅 = {kg:.2f} 公斤")  # 輸出結果
        else:
            print("輸入錯誤！")  # 如果不是 K 或 L，就提示錯誤

    elif choice == "4":  # 如果選 4，結束程式
        print("程式已結束，再見！")  # 提示結束
        break  # 結束迴圈

    else:  # 如果輸入不是 1/2/3/4
        print("沒有這個選項！")  # 提示輸入錯誤

