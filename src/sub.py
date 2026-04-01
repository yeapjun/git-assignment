def signup(users):
    print("\n=== 회원가입 ===")
    username = input("사용할 아이디: ")

    if username in users:
        print("이미 존재하는 아이디입니다.")
        return False

    password = input("사용할 비밀번호: ")
    confirm = input("비밀번호 확인: ")

    if password != confirm:
        print("비밀번호가 일치하지 않습니다.")
        return False

    users[username] = password
    print(f"회원가입이 완료되었습니다. 아이디: {username}")
    return True