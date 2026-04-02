users = {}

def login():
    print("\n=== 로그인 ===")
    username = input("아이디: ")
    password = input("비밀번호: ")

    if username not in users:
        print("존재하지 않는 아이디입니다.")
        return False

    if users[username] != password:
        print("비밀번호가 틀렸습니다.")
        return False

    print(f"{username}님, 환영합니다!")
    return True

def main():
    print("=== 프로그램 메뉴 ===")
    print("1. 로그인")
    print("2. 회원가입")
    print("3. 종료")

    choice = input("선택 (1-3): ")

    if choice == "1":
        login()
    elif choice == "2":
        from utils import signup
        signup(users)
    elif choice == "3":
        print("프로그램을 종료합니다.")
    else:
        print("잘못된 입력입니다.")

if __name__ == "__main__":
    main()