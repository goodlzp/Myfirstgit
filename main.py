# Simple interactive program for VS Code testing

def main():
    while True:
        user_input = input("请输入: ").strip()
        if user_input == "hello":
            print("你好，我的主人。")
            break
        else:
            print("重新输入正确词语")


if __name__ == "__main__":
    main()
