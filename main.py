from tkinter import *
from datetime import date
from Core.database import Base, engine, db
from modals import Users, Words
from tkinter import messagebox

Base.metadata.create_all(bind=engine)
window = Tk()
window.geometry("600x460")
window.title("Word Loop")
window.configure(bg="#F9F9F9")
window.resizable(False, False)
FONT_LABEL_LARGE = ("Arial", 14)
FONT_ENTRY = ("Arial", 10)
FONT_TITLE = ("Arial", 28, "bold")
FONT_MSG = ("Arial", 11)
FONT_LABEL = ("Arial", 12)
FONT_DAY =  {"font": ("Arial", 18), "fg": "#2ECC71","bg":"#F9F9F9"}
BTN_STYLE = {"font": ("Arial", 11), "bg": "#3F72AF", "fg": "white", "activebackground": "#2C5AA0"}
BTN_STYLEO = {"font": ("Arial", 11), "bg": "#2ECC71", "fg": "white", "activebackground": "#2C5AA0"}
BTN_LOGOUT_STYLE = {"font": ("Arial", 11), "bg": "#E74C3C", "fg": "white", "activebackground": "#C0392B"}



def open_dashboard(username, user_id,day):
    window.withdraw()
    dashboard = Toplevel(window)
    dashboard.protocol("WM_DELETE_WINDOW",window.destroy)
    dashboard.geometry("600x460")
    dashboard.title("Dashboard")
    dashboard.configure(bg="#F9F9F9")
    dashboard.grid_columnconfigure((0, 1, 2, 3), weight=1)
    dashboard.resizable(False, False)

    welcome = Label(dashboard, text=f"Welcome, {username}", font=FONT_TITLE, fg="#3F72AF", bg="#F9F9F9")
    welcome.grid(row=1, column=0, columnspan=2, pady=(10, 26), sticky="w", padx=90)

    day_label=Label(dashboard,text=f"day:{day}",**FONT_DAY)
    day_label.grid(row=1, column=1, columnspan=2, pady=(10, 26), sticky="e", padx=60)
    result_label = Label(
    dashboard,
    text="",
    fg="green",
    font=FONT_MSG,
    bg="#F9F9F9",
    wraplength=450,
    justify="left",
    anchor="w"
)
    result_label.grid(row=3, column=0, columnspan=4, pady=10, padx=40, sticky="w")
    
    def search(wordname):
        result = db.query(Words).filter(Words.WordName == wordname).first()
        if wordname=="":
            result_label.configure(text="Text box is empty!",fg="red")
        elif result:
            meaning = result.WordMeaning
            messagebox.showinfo("Found",f"Meaning of {wordname}: {meaning}")
       
        else:
            messagebox.showerror("Not Found", f"Meaning of '{wordname}' not found in database.")


    def back_to_login():
        dashboard.destroy()
        window.deiconify()

    lors_button = Button(dashboard, text="Logout", command=back_to_login, **BTN_LOGOUT_STYLE, width=8)
    lors_button.grid(row=0, column=0, sticky="nw", padx=10, pady=10)

    search_frame = Frame(dashboard, bg="#F9F9F9")
    search_frame.grid(row=2, column=0, columnspan=4, pady=10)

    search_entry = Entry(search_frame, width=30, font=("Arial", 13))
    search_entry.pack(side="left", padx=(0, 10))

    search_button = Button(
    search_frame,
    text="Search",
    command=lambda: search(search_entry.get().strip()),
    width=12,
    font=("Arial", 12),
    bg="#3F72AF",
    fg="white"
)
    search_button.pack(side="left")
    def open_add_new_word():
        dashboard.withdraw()
        add_new_page = Toplevel(window)
        add_new_page.protocol("WM_DELETE_WINDOW",window.destroy)
        add_new_page.geometry("600x460")
        add_new_page.title("Add New Word")
        add_new_page.configure(bg="#F9F9F9")
        add_new_page.resizable(False, False)


        dash_button = Button(add_new_page, text="Back", command=lambda: [add_new_page.destroy(), dashboard.deiconify()], **BTN_LOGOUT_STYLE, width=8)
        dash_button.grid(row=0, column=0, sticky="nw", padx=10, pady=10)

        Label(
    add_new_page,
    text="Add a new word",
    font=FONT_TITLE,
    fg="#3F72AF",
    bg="#F9F9F9"
    ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(22, 0), padx=(145, 0))
            


        input_box = Frame(add_new_page, bg="white", bd=2, relief="ridge")
        input_box.place(relx=0.5, rely=0.5, anchor="center", width=500, height=220)


        Label(input_box, text="Word Name:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=0, column=0, padx=10, pady=(25,10), sticky="e")
        wordName_entry = Entry(input_box, width=40, font=FONT_ENTRY)
        wordName_entry.grid(row=0, column=1, padx=10, pady=(25,10), sticky="w")

        Label(input_box, text="Meaning:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=1, column=0, padx=10, pady=(25,10), sticky="e")
        wordMeaning_entry = Entry(input_box, width=40, font=FONT_ENTRY)
        wordMeaning_entry.grid(row=1, column=1, padx=10, pady=(25,10), sticky="w")


        Label(input_box, text="Examples:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=2, column=0, padx=10, pady=(25,10), sticky="e")
        wordExamples_entry = Entry(input_box, width=40, font=FONT_ENTRY)
        wordExamples_entry.grid(row=2, column=1, padx=10, pady=(25,10), sticky="w")

        

        def add_word(word_name, word_meaning, word_examples):
            if word_name and word_meaning:
                new_word = Words(user_id=user_id, WordName=word_name, WordMeaning=word_meaning, WordExamples=word_examples, status=day)
                db.add(new_word)
                db.commit()
                
                messagebox.showinfo("Added",f"The word '{word_name}' was added successfully!")
                wordName_entry.delete(0, END)
                wordMeaning_entry.delete(0, END)
                wordExamples_entry.delete(0, END)
            else:
                messagebox.showerror("Error","Please enter the word and its meaning!")
                

        Add_button = Button(add_new_page, text="Add Word", command=lambda: add_word(wordName_entry.get().lstrip(), wordMeaning_entry.get().lstrip(), wordExamples_entry.get().lstrip()), **BTN_STYLE, width=20, height=2)
        Add_button.place(relx=0.5, rely=0.83, anchor="center")

    def open_Review_words():
        dashboard.withdraw()
        review_page = Toplevel(window)
        review_page.protocol("WM_DELETE_WINDOW",window.destroy)
        review_page.geometry("600x460")
        review_page.title("Review Words")
        review_page.configure(bg="#F9F9F9")
        review_page.resizable(False, False)



        dash_button = Button(
            review_page,
            text="Back",
            command=lambda: [review_page.destroy(), dashboard.deiconify()],
            **BTN_LOGOUT_STYLE,
         width=8
    )
        dash_button.grid(row=0, column=0, sticky="w", padx=10, pady=10)

  
        Label(
    review_page,
    text="Daily Word Log",
    font=FONT_TITLE,
    fg="#3F72AF",
    bg="#F9F9F9"
    ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(22, 0), padx=(164, 0))


        def progress():
            review_page.withdraw()
            progress_page = Toplevel(window)
            progress_page.protocol("WM_DELETE_WINDOW",window.destroy)
            progress_page.geometry("600x460")
            progress_page.title("Progress report")
            progress_page.configure(bg="#F9F9F9")
            progress_page.resizable(False, False)

            review_page_button = Button(
            progress_page,
            text="Back",
            command=lambda: [progress_page.withdraw(), review_page.deiconify()],
            **BTN_LOGOUT_STYLE,
         width=8
    )
            review_page_button.grid(row=0, column=0, sticky="w", padx=6, pady=10)
            Label(
    progress_page,
    text="progress Summary",
    font=FONT_TITLE,
    fg="#3F72AF",
    bg="#F9F9F9"
    ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(22, 0), padx=(130, 0))
            
            Label(
    progress_page,
    text="Learning a few words every day will take you far!",
    font=FONT_LABEL,
    fg="#2ECC71",
    bg="#F9F9F9"
).grid(row=1, column=0, columnspan=2, padx=133, pady=(22, 15), sticky="w")
            q_frame = Frame(progress_page, bg="white", bd=2, relief="ridge")
            q_frame.place(relx=0.5, rely=0.6, anchor="center", width=480, height=230)
            Noad=db.query(Words.status).filter(Words.user_id==user_id).distinct().all()
            count=len(Noad)
            Label(q_frame, text="Number of Active Days:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=0, column=0, padx=10, pady=(27, 10), sticky="e")
            num_active = Label(q_frame,text=count, font=FONT_LABEL_LARGE, fg="#112D4E", bg="white")
            num_active.grid(row=0, column=1, sticky="w", padx=10, pady=(27, 10))
            words1=db.query(Words.WordName).filter(Words.user_id==user_id).distinct().all()
            count1=len(words1)
            Label(q_frame, text="Total Words Added:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=1, column=0, padx=10, pady=(27, 10), sticky="ne")
            total = Label(q_frame,text=count1, font=FONT_LABEL_LARGE, fg="#112D4E", bg="white",
                               wraplength=300, justify="left")
            total.grid(row=1, column=1, sticky="w", padx=10, pady=(27, 10))
            ll=db.query(Words.status).filter(Words.user_id==user_id).distinct().all()
            lw = max([d[0] for d in ll])

            Label(q_frame, text="Last Active Day:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=2, column=0, padx=10, pady=(27, 10), sticky="ne")
            last = Label(q_frame,text=lw, font=FONT_LABEL_LARGE, fg="#112D4E", bg="white",
                                wraplength=300, justify="left")
            last.grid(row=2, column=1, sticky="w", padx=10, pady=(27, 10))
            
            
        Label(
    review_page,
    text="Click on a day to view the words you added on that day",
    font=FONT_LABEL,
    fg="#3F72AF",
    bg="#F9F9F9"
).grid(row=1, column=0, columnspan=2, padx=115, pady=(22, 15), sticky="w")
        log_button = Button(
            review_page,
            text="Log",
            command=progress,
            **BTN_STYLEO,
            
         width=8
    )
        log_button.grid(row=0, column=0, sticky="e", padx=20, pady=10)

        review_frame = Frame(review_page, bg="#F9F9F9")
        review_frame.grid(row=2, column=0, sticky="w", padx=30, pady=20)

        total_days = list(range(1, day + 1))
        active_days = db.query(Words.status).filter(Words.user_id == user_id).distinct().all()
        active_days = set([d[0] for d in active_days])

        button_per_page=42
        current_page=0
        columns = 7 
        def show_page(page):
            for widget in review_frame.winfo_children():
                widget.destroy()
            start=page*button_per_page
            end=start+button_per_page
            page_days=total_days[start:end]
            for index, current_day in enumerate(page_days):
                color = "green" if current_day in active_days else "red"
                row = index // columns
                column = index % columns
                day_button = Button(
                review_frame,
                text=f"Day {current_day}",
                command=lambda d=current_day,c=color: word_details(d, review_page,c),
                fg=color,
                width=8, 
                height=1   
        )
                day_button.grid(row=row, column=column, padx=6, pady=6, sticky="nsew")
                for i in range(columns):
                    review_frame.grid_columnconfigure(i, weight=1)
            def change_page(delta):
                nonlocal current_page
                current_page+=delta
                show_page(current_page)
            if page > 0:
                Button(
        review_frame,
        text="⬅ Previous",
        command=lambda: change_page(-1),
        fg="#3F72AF"
    ).grid(row=8, column=0, columnspan=2, padx=10, pady=(20, 0), sticky="w")

            if end < len(total_days):
                Button(
        review_frame,
        text="Next ➡",
        command=lambda: change_page(1),
        fg="#3F72AF"
    ).grid(row=8, column=columns - 2, columnspan=2, padx=10, pady=(20, 0), sticky="e")

        
        show_page(current_page)

    def word_details(d, review_page, color):
        if color == "red":
            messagebox.showwarning("Warning", "No words for today!")
            return

        review_page.withdraw()
        word_details_page = Toplevel(window)
        word_details_page.protocol("WM_DELETE_WINDOW", window.destroy)
        word_details_page.geometry("600x460")
        word_details_page.title("Word Details")
        word_details_page.configure(bg="#F9F9F9")
        word_details_page.resizable(False, False)


        Button(word_details_page, text="Back",
           command=lambda: [word_details_page.destroy(), review_page.deiconify()],
           **BTN_LOGOUT_STYLE, width=10).place(x=10, y=10)

        words = db.query(Words).filter(Words.user_id == user_id, Words.status == d).all()

        index = [0]

   
        Label(word_details_page, text="Word Details", font=("Arial", 28, "bold"),
          fg="#2C5AA0", bg="#F9F9F9").place(relx=0.5, y=30, anchor="n")

    
        card_frame = Frame(word_details_page, bg="white", bd=2, relief="ridge")
        card_frame.place(relx=0.5, rely=0.5, anchor="center", width=480, height=230)

        Label(card_frame, text="Word Name:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=0, column=0, padx=10,pady=(27, 10), sticky="e")
        word_name_label = Label(card_frame, font=FONT_LABEL_LARGE, fg="#112D4E", bg="white")
        word_name_label.grid(row=0, column=1, sticky="w", padx=10, pady=(27, 10))

        Label(card_frame, text="Meaning:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=1, column=0, padx=10, pady=(27, 10), sticky="ne")
        word_meaning_label = Label(card_frame, font=FONT_LABEL_LARGE, fg="#112D4E", bg="white",
                               wraplength=300, justify="left")
        word_meaning_label.grid(row=1, column=1, sticky="w", padx=10, pady=(27, 10))

        Label(card_frame, text="Examples:", font=FONT_LABEL_LARGE, fg="#112D4E", bg="white").grid(row=2, column=0, padx=10, pady=(27, 10), sticky="ne")
        word_examples_label = Label(card_frame, font=FONT_LABEL_LARGE, fg="#112D4E", bg="white",
                                wraplength=300, justify="left")
        word_examples_label.grid(row=2, column=1, sticky="w", padx=10, pady=(27, 10))


        def show_words():
            if words:
                word = words[index[0]]
                word_name_label.config(text=word.WordName)
                word_meaning_label.config(text=word.WordMeaning)
                word_examples_label.config(text=word.WordExamples)
            else:
                word_name_label.config(text="No words")
                word_meaning_label.config(text="")
                word_examples_label.config(text="")

        def next_word():
            if index[0] < len(words) - 1:
                index[0] += 1
                show_words()

        def pre_word():
            if index[0] > 0:
                index[0] -= 1
                show_words()

        def del_word():
            wn = db.query(Words).filter(Words.WordName == word_name_label.cget("text")).first()
            if wn:
                db.delete(wn)
                db.commit()
                words.remove(wn)
                messagebox.showinfo("success","The selected word was successfully deleted.")
            if index[0] >= len(words):
                index[0] = max(0, len(words) - 1)
            show_words()
        
            
        show_words()

        btn_frame = Frame(word_details_page, bg="#F9F9F9")
        btn_frame.place(relx=0.5, rely=0.9, anchor="center")

    
        Button(btn_frame, text="← Previous", command=pre_word,
           font=("Arial", 11, "bold"), bg="#3498DB", fg="white", activebackground="#2980B9",
           width=12, height=2).pack(side="left", padx=8)

    
        Button(btn_frame, text="❌ Delete", command=del_word,
           font=("Arial", 11, "bold"), bg="#E74C3C", fg="white", activebackground="#C0392B",
           width=12, height=2).pack(side="left", padx=8)
        def save_changes(nnw,nmw,new,w1,bu):
            word_name_label.config(text=nnw.get())
            word_name_label.grid(row=0, column=1, sticky="w", padx=10, pady=10)
            word_meaning_label.config(text=nmw.get())
            word_meaning_label.grid(row=1, column=1, sticky="w", padx=10, pady=10)
            word_examples_label.config(text=new.get())
            word_examples_label.grid(row=2, column=1, sticky="w", padx=10, pady=10)
            upword=db.query(Words).filter(Words.WordName==w1).first()
            if upword:
                upword.WordName=nnw.get()
                upword.WordMeaning=nmw.get()
                upword.WordExamples=new.get()
                db.commit()
                
            nnw.grid_forget()
            nmw.grid_forget()
            new.grid_forget()
            bu.config(text="✏️ Edit",command=lambda :edi_word(ee))
        def edi_word(bu):
            
            word_name_label.grid_forget()
            word_meaning_label.grid_forget()
            word_examples_label.grid_forget()
            wne = Entry(card_frame, width=36,font=FONT_LABEL_LARGE)
            wne.insert(0,word_name_label.cget("text"))
            wne.grid(row=0, column=1, sticky="w", padx=10, pady=(20,10))
            wme= Entry(card_frame, width=36,font=FONT_LABEL_LARGE)
            wme.insert(0,word_meaning_label.cget("text"))
            wme.grid(row=1, column=1, sticky="w", padx=10, pady=(20,10))
            
            wee=Entry(card_frame, width=36,font=FONT_LABEL_LARGE)
            wee.insert(0,word_examples_label.cget("text"))
            wee.grid(row=2, column=1, sticky="w", padx=10, pady=(20,10))
            bu.config(text="Save" ,command=lambda:save_changes(wne,wme,wee,word_name_label.cget("text"),bu))
            
        
    
        ee=Button(btn_frame, text="✏️ Edit", command=lambda :edi_word(ee),
           font=("Arial", 11, "bold"), bg="#2ECC71", fg="white", activebackground="#27AE60",
           width=12, height=2)
        ee.pack(side="left", padx=8)
            
    
        Button(btn_frame, text="Next →", command=next_word,
           font=("Arial", 11, "bold"), bg="#3498DB", fg="white", activebackground="#2980B9",
           width=12,height=2).pack(side="left", padx=8)


    btn_frame = Frame(dashboard, bg="#F9F9F9")
    btn_frame.grid(row=5, column=0, columnspan=2, pady=20,sticky="e",padx=55)
    
    add_word_label = Button(btn_frame, text="\nAdd New Word➕", command=open_add_new_word, width=18, height=8,
                            font=("Arial", 12, "bold"), bg="#2ECC71", fg="white", activebackground="#27AE60")
    add_word_label.pack(side="left", padx=15)

    review_w = Button(btn_frame, text="\nReview Words📖", command=open_Review_words, width=18, height=8,
                      font=("Arial", 12, "bold"), bg="#3498DB", fg="white", activebackground="#2980B9")
    review_w.pack(side="left", padx=15)


def login():
    username = un.get()
    entered_password = password.get()
    user = db.query(Users).filter(Users.username == username, Users.password == entered_password).first()
    if user:
        user.status = (date.today() - user.join_day).days+1
        db.commit()
        open_dashboard(user.username, user.id,user.status)
    else:
        
        messagebox.showerror("Error","Invalid username or password!")
def signup():
    username = un.get()
    entered_password = password.get()
    join_day=date.today()
    
    has_digit = any(char.isdigit() for char in entered_password)
    has_upper = any(char.isupper() for char in entered_password)
    user = db.query(Users).filter(Users.username == username).first()

    if user:
        messagebox.showerror("Error","Username already exists!")
    elif len(username)<6:
        messagebox.showerror("Error","username must be at least 6 characters")
    elif len(entered_password) < 8:
        
        messagebox.showerror("Error","Password must be at least 8 characters")
    elif not has_digit:
  
        messagebox.showerror("Error","Password must include at least one number")

    elif not has_upper:
      
        messagebox.showerror("Error","Password must include at least one uppercase letter")
        
    else:
        user = Users(username=username, password=entered_password,join_day=join_day,status=1)
        db.add(user)
        db.commit()
        open_dashboard(username, user.id,user.status)

Label(window, text="Word Loop", font=FONT_TITLE, fg="#3F72AF", bg="#F9F9F9").grid(row=0, column=0, columnspan=2, pady=(30, 10))

description = "An app to add, review, and search your daily English words — helping you learn vocabulary faster."
Label(window, text=description, wraplength=520, font=FONT_LABEL, fg="#112D4E", bg="#F9F9F9", justify="center").grid(row=1, column=0, columnspan=2, padx=40, pady=(0, 20))

Label(window, text="Login or Sign Up to Word Loop", font=("Arial", 14, "italic"), fg="#3F72AF", bg="#F9F9F9").grid(row=2, column=0, columnspan=2, pady=(0, 20))

Label(window, text="Username:", font=FONT_LABEL, fg="#112D4E", bg="#F9F9F9").grid(row=4, column=0, columnspan=2, pady=5, sticky="n")
un = Entry(window, width=36)
un.grid(row=5, column=0, columnspan=2, pady=5)

Label(window, text="Password:", font=FONT_LABEL, fg="#112D4E", bg="#F9F9F9").grid(row=6, column=0, columnspan=2, pady=5, sticky="n")
password = Entry(window, show="*", width=36)
password.grid(row=7, column=0, columnspan=2, pady=5)

btn_frame = Frame(window, bg="#F9F9F9")
btn_frame.grid(row=9, column=0, columnspan=2, pady=25)

login_button = Button(btn_frame, text="Login", command=login, **BTN_STYLE, width=14)
login_button.pack(side="left", padx=10)

signup_button = Button(btn_frame, text="Signup", command=signup, **BTN_STYLE, width=14)
signup_button.pack(side="left", padx=10)

window.mainloop()
