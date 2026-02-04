import tkinter as tk
from tkinter import messagebox, ttk

class BisectionQuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("二分法プログラム学習アプリ")
        self.root.geometry("1100x700")

        # --- 問題データ ---
        # 行番号: {コード文, 正解の説明, 選択肢リスト}
        self.quiz_data = {
            10: {
                "code": "if f_general(x, A, B, C, D) * f_general(x_next, A, B, C, D) < 0:",
                "answer": "解が含まれることが確認できた区間の両端を戻り値として返します。",
                "options": [
                    "中点における関数の値がちょうど0になった場合、完全な解とみなします。",
                    "外部ライブラリとして読み込まれた際にのみ、このブロックを実行します。",
                    "解が含まれることが確認できた区間の両端を戻り値として返します。",
                    "計算の最大試行回数に達したかどうかを判定します。"
                ]
            },
            29: {
                "code": "if f_M == 0:",
                "answer": "中点での関数の値がちょうど0になった場合、完全な解とみなします。",
                "options": [
                    "中点での関数の値がちょうど0になった場合、完全な解とみなします。",
                    "区間を半分に絞り込むための判定を行います。",
                    "初期探索範囲を決定します。",
                    "計算された近似解の平均を最終解として採用します。"
                ]
            },
            31: {
                "code": "elif f_general(x_L, A, B, C, D) * f_M < 0:",
                "answer": "解が左側の半区間に存在するかどうかを判定します。",
                "options": [
                    "解が左側の半区間に存在するかどうかを判定します。",
                    "許容誤差を下回ったかどうかを判定します。",
                    "関数の傾きが正であるかを確認します。",
                    "収束が速すぎる場合にループを抜けます。"
                ]
            }
        }

        self.user_selections = {}
        self.setup_ui()

    def setup_ui(self):
        # メインフレーム
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 左側：ソースコード表示エリア
        code_frame = tk.LabelFrame(main_frame, text="あなたの提出したコード", padx=10, pady=10)
        code_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        code_text = (
            " 8  while x < SEARCH_RANGE:\n"
            " 9      x_next = x + STEP_SIZE\n"
            "10      if f_general(x, A, B, C, D) * f_general(x_next, A, B, C, D) < 0:\n"
            "11          return x, x_next\n"
            "...\n"
            "28      f_M = f_general(x_M, A, B, C, D)\n"
            "29      if f_M == 0:\n"
            "30          break\n"
            "31      elif f_general(x_L, A, B, C, D) * f_M < 0:\n"
            "32          x_R = x_M\n"
        )
        
        display_code = tk.Label(code_frame, text=code_text, justify=tk.LEFT, font=("Consolas", 11), bg="white", anchor="nw")
        display_code.pack(fill=tk.BOTH, expand=True)

        # 右側：設問エリア
        quiz_frame = tk.LabelFrame(main_frame, text="説明を選択", padx=10, pady=10)
        quiz_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        for line_num, data in self.quiz_data.items():
            lbl = tk.Label(quiz_frame, text=f"{line_num} 行目: {data['code']}", font=("MS Gothic", 10, "bold"))
            lbl.pack(anchor="w", pady=(10, 0))

            combo = ttk.Combobox(quiz_frame, values=data['options'], width=60, state="readonly")
            combo.set("--- 選択してください ---")
            combo.pack(anchor="w", pady=(0, 10))
            self.user_selections[line_num] = combo

        # 下部：提出ボタン
        submit_btn = tk.Button(self.root, text="解答を提出する", command=self.check_answers, bg="#4CAF50", fg="white", font=("MS Gothic", 12, "bold"))
        submit_btn.pack(pady=20)

    def check_answers(self):
        correct_count = 0
        total = len(self.quiz_data)

        for line_num, combo in self.user_selections.items():
            if combo.get() == self.quiz_data[line_num]["answer"]:
                correct_count += 1
        
        messagebox.showinfo("結果", f"全{total}問中、{correct_count}問正解です！")

if __name__ == "__main__":
    root = tk.Tk()
    app = BisectionQuizApp(root)
    root.mainloop()
