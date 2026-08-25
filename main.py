import streamlit as st

st.title('나의 첫 streamlit 프로젝트')
st.write('Hello streamlit')
import random
import time

# 당첨 조합 및 확률 설정 (가중치 총합 = 100)
OUTCOMES = [
    ('7️⃣', 0.02, 11.0),   # 2% 확률, 배당 11배
    ('⭐️', 0.10, 3.0),    # 10% 확률, 배당 3배
    ('🔔', 0.28, 1.5),    # 28% 확률, 배당 1.5배
    ('🍋', 0.30, 1.0),    # 30% 확률, 배당 1배 (원금)
    ('🍒', 0.30, 0.5)     # 30% 확률, 배당 0.5배 (반액)
]

SYMBOLS = [item[0] for item in OUTCOMES]
WEIGHTS = [item[1] for item in OUTCOMES]
PAYOUT_MAP = {item[0]: item[2] for item in OUTCOMES}

# 배팅 옵션 목록
BET_OPTIONS = {
    '1': 3000,
    '2': 5000,
    '3': 10000,
    '4': 30000,
    '5': 50000
}

def spin_slot():
    """정해진 확률(가중치)에 따라 3개 연속 기호를 결정합니다."""
    selected_symbol = random.choices(SYMBOLS, weights=WEIGHTS, k=1)[0]
    return [selected_symbol, selected_symbol, selected_symbol]

def print_row(row):
    print("\n[  슬롯 돌아가는 중...  ]")
    time.sleep(1)
    print("--------------------")
    print(f"  | {row[0]} | {row[1]} | {row[2]} |")
    print("--------------------")

def get_bet_amount(balance):
    """6가지 배팅 옵션을 선택받는 함수"""
    while True:
        print("\n--- 배팅 금액을 선택하세요 ---")
        print("1) 3,000원")
        print("2) 5,000원")
        print("3) 10,000원")
        print("4) 30,000원")
        print("5) 50,000원")
        print("6) 자유 금액 입력")
        print("q) 게임 종료")
        
        choice = input("선택 (1~6 / q): ").strip().lower()
        
        if choice == 'q':
            return None
            
        if choice in BET_OPTIONS:
            bet = BET_OPTIONS[choice]
        elif choice == '6':
            custom_bet = input("원하시는 배팅 금액을 입력하세요: ").strip()
            if not custom_bet.isdigit():
                print("올바른 숫자를 입력해 주세요.")
                continue
            bet = int(custom_bet)
        else:
            print("1~6 사이의 번호 또는 'q'를 입력해 주세요.")
            continue

        if bet <= 0:
            print("배팅 금액은 0원보다 커야 합니다.")
            continue
        if bet > balance:
            print(f"잔액이 부족합니다! (현재 잔액: {balance:,.0f}원)")
            continue
            
        return bet

def main():
    balance = 100000  # 초기 시드머니 100,000원
    print("🎰 파이썬 슬롯머신 게임 (초기 자금: 100,000원) 🎰")
    
    while balance > 0:
        print(f"\n💰 현재 잔액: {balance:,.0f}원")
        
        bet = get_bet_amount(balance)
        if bet is None:
            print("게임을 종료합니다. 감사합니다!")
            break
            
        balance -= bet
        print(f"\n👉 배팅한 금액: {bet:,.0f}원")
        
        row = spin_slot()
        print_row(row)
        
        symbol = row[0]
        multiplier = PAYOUT_MAP[symbol]
        winnings = bet * multiplier
        balance += winnings
        
        print(f"결과: {symbol} 3개 일치! (배당률 x{multiplier})")
        print(f"획득 금액: {winnings:,.0f}원 (정산: {winnings - bet:+,.0f}원)")
        
        if balance <= 0:
            print("\n💸 잔액을 모두 소진하셨습니다. 게임 오버!")

if __name__ == "__main__":
    main()
