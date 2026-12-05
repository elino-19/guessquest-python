import json
import random
from pathlib import Path

BASE = Path(__file__).resolve().parent

class Player:
    def __init__(self, name, score=0):
        self.name = name
        self.score = score

class Game:
    def __init__(self, data):
        self.questions = random.sample(list(data.items()), 6)
        self.current = 0
        self.score = 0
        self.attempts = 3

    def get_question(self):
        return self.questions[self.current][1] if self.current < len(self.questions) else None

    def check_answer(self, answer):
        if self.get_question() is None or self.attempts == 0:
            return False
        if answer.strip().casefold() == self.questions[self.current][0].casefold():
            self.score += 1
            self.current += 1
            self.attempts = 3
            return True
        self.attempts -= 1
        return False

class Leaderboard:
    def __init__(self, file):
        self.file = Path(file)
        self.load()

    def load(self):
        try:
            data = json.loads(self.file.read_text(encoding='utf-8'))
            if not isinstance(data, list) or any(not isinstance(p, dict) or not isinstance(p.get('name'), str) or type(p.get('score')) is not int or not 0 <= p['score'] <= 6 for p in data):
                raise ValueError('Invalid leaderboard format')
            self.players = data
            self.rank()
        except FileNotFoundError:
            self.players = []
        # Other errors are reported by the application rather than silently erased.

    def rank(self):
        # Bubble sort: preserve the original coursework algorithm.
        for i in range(len(self.players)):
            for j in range(len(self.players) - i - 1):
                if self.players[j]['score'] < self.players[j+1]['score']:
                    self.players[j], self.players[j+1] = self.players[j+1], self.players[j]
        self.players = self.players[:10]

    def add_player(self, player):
        self.players.append({'name': player.name, 'score': player.score})
        self.rank()
        self.file.write_text(json.dumps(self.players, indent=4), encoding='utf-8')

class App:
    def __init__(self, root, ctk):
        self.root, self.ctk = root, ctk
        self.bg, self.panel, self.accent = '#0F172A', '#1E293B', '#4F46E5'
        self.muted = '#94A3B8'
        root.title('GuessQuest | Word Guessing Game')
        root.geometry('1100x650')
        root.minsize(950, 600)
        root.configure(fg_color=self.bg)
        self.data = json.loads((BASE / 'items.json').read_text(encoding='utf-8'))
        if not isinstance(self.data, dict) or len(self.data) < 6 or any(not isinstance(v, str) for v in self.data.values()):
            raise ValueError('items.json must contain at least six word/clue pairs')
        self.leaderboard = Leaderboard(BASE / 'leaderboard.json')
        self.player = self.game = None
        self.active = False
        self.label(root, 'GuessQuest', 28, bold=True).pack(anchor='w', padx=24, pady=(18, 0))
        self.label(root, 'THINK. GUESS. WIN.', 12, color=self.muted).pack(anchor='w', padx=25, pady=(0, 18))
        body = ctk.CTkFrame(root, fg_color='transparent')
        body.pack(fill='both', expand=True, padx=20, pady=(0,20))
        body.grid_columnconfigure(1, weight=1)
        body.grid_rowconfigure(0, weight=1)
        self.menu = ctk.CTkFrame(body, width=185, fg_color=self.panel)
        self.center = ctk.CTkFrame(body, fg_color=self.panel)
        self.right = ctk.CTkFrame(body, width=215, fg_color=self.panel)
        for i, frame in enumerate((self.menu,self.center,self.right)):
            frame.grid(row=0,column=i,sticky='nsew',padx=5)
        self.menu.grid_propagate(False)
        self.right.grid_propagate(False)
        self.menu.pack_propagate(False)
        self.right.pack_propagate(False)
        self.label(self.menu,'MENU',12,color=self.muted).pack(anchor='w',padx=16,pady=20)
        self.button(self.menu,'New Game',self.new_game)
        self.button(self.menu,'Play Again',self.play_again)
        self.button(self.menu,'How to Play',self.help)
        self.player_label = self.label(self.menu,'Player: —',13,color=self.muted)
        self.player_label.pack(pady=20)
        self.button(self.menu,'Quit Game',root.destroy,color='#991B1B',side='bottom')
        self.show_welcome()
        self.update_leaderboard()

    def label(self, parent, text, size=16, bold=False, color='#F8FAFC', **kwargs):
        return self.ctk.CTkLabel(parent,text=text,font=('Segoe UI',size,'bold' if bold else 'normal'),text_color=color,**kwargs)

    def button(self,parent,text,command,color=None,side='top'):
        b=self.ctk.CTkButton(parent,text=text,command=command,fg_color=color or self.accent,height=40,font=('Segoe UI',14,'bold'))
        b.pack(side=side,fill='x',padx=16,pady=6)
        return b

    def clear(self):
        for widget in self.center.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.active=False
        self.clear()
        self.label(self.center,'Welcome to GuessQuest',27,True).pack(pady=(90,10))
        self.label(self.center,'Six clues. Three attempts per clue.\nHow many can you guess?',17,color=self.muted).pack(pady=20)
        self.button(self.center,'Start New Game',self.new_game)

    def confirm_leave(self):
        from tkinter import messagebox
        return not self.active or messagebox.askyesno('Leave game?','Your current game will not be saved.')

    def new_game(self):
        if not self.confirm_leave(): return
        self.active=False
        self.clear()
        self.label(self.center,'Ready to play?',26,True).pack(pady=(80,20))
        self.name_entry=self.ctk.CTkEntry(self.center,placeholder_text='Enter your name',height=45)
        self.name_entry.pack(fill='x',padx=35,pady=12)
        self.feedback=self.label(self.center,'',14,color='#F87171')
        self.feedback.pack()
        self.button(self.center,'Start Game',self.start_game)
        self.name_entry.bind('<Return>',lambda e:self.start_game())
        self.name_entry.focus_set()

    def start_game(self):
        name=self.name_entry.get().strip()
        if not name or len(name)>24:
            self.feedback.configure(text='Enter a name between 1 and 24 characters.')
            return
        self.player=Player(name)
        self.begin()

    def begin(self):
        self.game=Game(self.data)
        self.active=True
        self.player_label.configure(text='Player: '+self.player.name,wraplength=155)
        self.clear()
        self.stats=self.label(self.center,'',16,True)
        self.stats.pack(pady=(25,12))
        self.progress=self.ctk.CTkProgressBar(self.center,progress_color='#818CF8')
        self.progress.pack(fill='x',padx=30,pady=8)
        self.label(self.center,'GUESS THE WORD',13,True,color='#A5B4FC').pack(pady=(25,10))
        self.question=self.label(self.center,'',19,wraplength=400)
        self.question.pack(padx=20,pady=15)
        self.answer=self.ctk.CTkEntry(self.center,placeholder_text='Enter your answer...',height=45)
        self.answer.pack(fill='x',padx=30,pady=12)
        self.answer.bind('<Return>',lambda e:self.submit())
        self.button(self.center,'Submit Answer',self.submit)
        self.feedback=self.label(self.center,'',14,wraplength=400)
        self.feedback.pack(pady=12)
        self.refresh_question()
        self.answer.focus_set()

    def refresh_question(self):
        g=self.game
        self.stats.configure(text=f'Question {g.current+1}/6    Score {g.score}    Attempts {g.attempts}/3')
        self.progress.set(g.current/6)
        self.question.configure(text=g.get_question())

    def submit(self):
        if not self.active: return
        answer=self.answer.get().strip()
        if not answer:
            self.feedback.configure(text='Please enter an answer.',text_color='#FBBF24')
            return
        correct_word=self.game.questions[self.game.current][0]
        correct=self.game.check_answer(answer)
        self.answer.delete(0,'end')
        if self.game.get_question() is None or self.game.attempts==0:
            self.end_game(None if correct else correct_word)
            return
        self.refresh_question()
        self.feedback.configure(text='Correct! +1 point' if correct else 'Incorrect. Try again!',text_color='#4ADE80' if correct else '#F87171')

    def end_game(self, missed):
        self.active=False
        self.player.score=self.game.score
        warning=''
        try:
            self.leaderboard.add_player(self.player)
        except OSError:
            warning='Score could not be saved to disk.'
        self.update_leaderboard()
        self.clear()
        self.label(self.center,'Game Complete!' if missed is None else 'Game Over',27,True).pack(pady=(55,15))
        self.label(self.center,f'{self.player.score} / 6',54,True,color='#A5B4FC').pack(pady=15)
        if missed is not None:
            self.label(self.center,'The correct answer was '+missed,16,wraplength=400).pack(pady=10)
        if warning: self.label(self.center,warning,13,color='#F87171').pack()
        self.button(self.center,'Play Again',self.play_again)
        self.button(self.center,'New Player',self.new_game)

    def play_again(self):
        if self.player is None:
            self.new_game()
        elif self.confirm_leave():
            self.begin()

    def help(self):
        from tkinter import messagebox
        messagebox.showinfo('How to Play','Guess the word from each clue.\nSix randomly selected clues per game.\nThree attempts per clue.\nEach correct answer earns one point.\nRunning out of attempts ends the game.\nYour score is saved to the top-ten leaderboard.')

    def update_leaderboard(self):
        for widget in self.right.winfo_children(): widget.destroy()
        self.label(self.right,'Leaderboard',19,True,color='#FBBF24').pack(pady=20)
        self.label(self.right,'TOP 10 PLAYERS',12,color=self.muted).pack(pady=(0,12))
        if not self.leaderboard.players:
            self.label(self.right,'No scores yet',14,color=self.muted).pack()
        for i,p in enumerate(self.leaderboard.players,1):
            row=self.ctk.CTkFrame(self.right,fg_color=self.bg)
            row.pack(fill='x',padx=10,pady=3)
            self.label(row,f'{i:02}',12,color=self.muted).pack(side='left',padx=7)
            self.label(row,p['name'][:15],13).pack(side='left')
            self.label(row,str(p['score']),14,True,color='#A5B4FC').pack(side='right',padx=8)

if __name__ == '__main__':
    import customtkinter as ctk
    from tkinter import messagebox
    ctk.set_appearance_mode('dark')
    root=ctk.CTk()
    try:
        app=App(root,ctk)
    except (OSError, ValueError) as exc:
        messagebox.showerror('Unable to start GuessQuest',str(exc))
        root.destroy()
    else:
        root.mainloop()
