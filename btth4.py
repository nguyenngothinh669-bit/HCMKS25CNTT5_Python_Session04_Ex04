def number_guessing_lucky_game ():
    lucky_number = 79
    limited_number = 5
    guess_number= 1
    guess_right = False

    while guess_right <= limited_number:
        guess = int(input(f"Lượt đoán {guess_number} - Nhập số của bạn: "))

        if guess == lucky_number:
            print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
            guess_right = True
            break
        elif guess < lucky_number:
            print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
        else:
            print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")

        guess_number += 1

    print("--- TRÒ CHƠI KẾT THÚC ---")

if __name__ == "__main__":
    number_guessing_lucky_game()
