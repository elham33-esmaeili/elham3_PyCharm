
from tkinter import *
from tkinter import  ttk , messagebox
import sqlite3

window = Tk()

window.title("مدیریت کارهای روزانه")
window.geometry("800x800")
window.resizable(width=False, height=False)
window.config(bg="#E8EAF6")

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    font=("B Nazanin", 12),
    rowheight=30
)

style.map(
    "Treeview",
    background=[("selected", "indigo")],
    foreground=[("selected", "white")]
)

style.configure(
    "Treeview.Heading",
    font=("B Titr", 12, "bold"),
    background="indigo",
    foreground="white"
)

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

title = Label(
    window,
    text="✨ سامانه مدیریت کارهای روزانه ✨",
    font=("B Titr", 18, "bold"),
    bg="#F8E8C8",
    fg="#4B2E83"
)
title.pack(pady=10)

def create_task():
    def save():
            title = entry_title.get()
            date = entry_date.get()
            priority = entry_priority.get()
            category = combo_category.get()
            task_status = combo_status.get()

            if not priority.isdigit():
                messagebox.showwarning("خطا", "اولویت باید عدد باشد.")
                return
            if title and date and priority and category and task_status:
                cursor.execute(
                    "INSERT INTO tasks(title,category,data,priority,status) VALUES(?,?,?,?,?)",
                    (title, category, date, priority, task_status)
                )

                conn.commit()
                messagebox.showinfo("موفق", "کار با موفقیت ذخیره شد.")
                task_window.destroy()

            else:
                messagebox.showwarning("خطا", "لطفاً همه فیلدها را پر کنید.")

    task_window = Toplevel(window)
    task_window.title("افزودن کار")
    task_window.geometry("500x550")
    task_window.config(bg="#E8EAF6")
    task_window.resizable(False, False)
    task_window.grab_set()
    main_frame = Frame(
        task_window,
        bg="white",
        bd=2,
        relief="groove"
    )

    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    Label(
        main_frame,
        text="عنوان کار",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=0, column=0, padx=15, pady=15, sticky="e")

    entry_title = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )

    entry_title.grid(row=0, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="دسته‌بندی",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=1, column=0, padx=15, pady=15, sticky="e")

    combo_category = ttk.Combobox(
        main_frame,
        state="readonly",
        width=26,
        font=("B Nazanin", 12)
    )

    combo_category["values"] = ("شخصی", "درسی", "کاری")
    combo_category.current(0)

    combo_category.grid(row=1, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="تاریخ",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=2, column=0, padx=15, pady=15, sticky="e")

    entry_date = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )

    entry_date.grid(row=2, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="اولویت",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=3, column=0, padx=15, pady=15, sticky="e")

    entry_priority = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )
    entry_priority.grid(row=3, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="وضعیت",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=4, column=0, padx=15, pady=15, sticky="e")

    combo_status = ttk.Combobox(
        main_frame,
        state="readonly",
        width=26,
        font=("B Nazanin", 12)
    )

    combo_status["values"] = ("انجام نشده", "انجام شده")
    combo_status.current(0)

    combo_status.grid(row=4, column=1, padx=15, pady=15)

    Button(
        main_frame,
        text="💾 ذخیره",
        command=save,
        bg="indigo",
        fg="white",
        font=("B Titr", 11),
        width=15,
        cursor="hand2"
    ).grid(row=5, column=0, columnspan=2, pady=25)

def edit_task():

    def edit():
        title = entry_title.get()
        priority = entry_priority.get()
        category = combo_category.get()
        task_status = combo_status.get()

        if title and priority and category and task_status:

            cursor.execute(
                "UPDATE tasks SET priority=?, category=?, status=? WHERE title=?",
                (priority, category, task_status, title)
            )

            if cursor.rowcount == 0:
                messagebox.showwarning("خطا", "کاری با این عنوان پیدا نشد.")

            else:
                conn.commit()
                messagebox.showinfo("موفق", "کار با موفقیت ویرایش شد.")
                edit_window.destroy()

        else:
            messagebox.showwarning("خطا", "لطفاً اطلاعات را کامل وارد کنید.")

    edit_window = Toplevel(window)
    edit_window.title("ویرایش کار")
    edit_window.geometry("500x500")
    edit_window.config(bg="#E8EAF6")
    edit_window.resizable(False, False)
    edit_window.grab_set()

    main_frame = Frame(
        edit_window,
        bg="white",
        bd=2,
        relief="groove"
    )

    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    Label(
        main_frame,
        text="عنوان کار",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=0, column=0, padx=15, pady=15, sticky="e")

    entry_title = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )

    entry_title.grid(row=0, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="اولویت",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=1, column=0, padx=15, pady=15, sticky="e")

    entry_priority = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )

    entry_priority.grid(row=1, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="دسته‌بندی",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=2, column=0, padx=15, pady=15, sticky="e")

    combo_category = ttk.Combobox(
        main_frame,
        state="readonly",
        width=26,
        font=("B Nazanin", 12)
    )

    combo_category["values"] = ("شخصی", "درسی", "کاری")
    combo_category.current(0)

    combo_category.grid(row=2, column=1, padx=15, pady=15)

    Label(
        main_frame,
        text="وضعیت",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=3, column=0, padx=15, pady=15, sticky="e")

    combo_status = ttk.Combobox(
        main_frame,
        state="readonly",
        width=26,
        font=("B Nazanin", 12)
    )

    combo_status["values"] = ("انجام نشده", "انجام شده")
    combo_status.current(0)

    combo_status.grid(row=3, column=1, padx=15, pady=15)

    Button(
        main_frame,
        text="✏️ ویرایش",
        command=edit,
        bg="indigo",
        fg="white",
        font=("B Titr", 11),
        width=15,
        cursor="hand2"
    ).grid(row=4, column=0, columnspan=2, pady=25)

def delete_task():

    def delete():
        title = entry_title.get()

        if title:
            cursor.execute("DELETE FROM tasks WHERE title=?", (title,))

            if cursor.rowcount == 0:
                messagebox.showwarning("خطا", "کاری با این عنوان پیدا نشد.")
            else:
                conn.commit()
                messagebox.showinfo("موفق", "کار با موفقیت حذف شد.")
                delete_window.destroy()

        else:
            messagebox.showwarning("خطا", "لطفاً عنوان کار را وارد کنید.")

    delete_window = Toplevel(window)
    delete_window.title("حذف کار")
    delete_window.geometry("500x280")
    delete_window.config(bg="#E8EAF6")
    delete_window.resizable(False, False)
    delete_window.grab_set()

    main_frame = Frame(
        delete_window,
        bg="white",
        bd=2,
        relief="groove"
    )

    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    Label(
        main_frame,
        text="عنوان کار",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=0, column=0, padx=15, pady=25, sticky="e")

    entry_title = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )

    entry_title.grid(row=0, column=1, padx=15, pady=25)

    Button(
        main_frame,
        text="🗑️ حذف",
        command=delete,
        bg="firebrick",
        fg="white",
        font=("B Titr", 11),
        width=15,
        cursor="hand2"
    ).grid(row=1, column=0, columnspan=2, pady=25)

def show_tasks():

        show_window = Toplevel(window)
        show_window.title("نمایش همه کارها")
        show_window.geometry("1000x500")

        tree = ttk.Treeview(
            show_window,
            columns=("title", "category", "date", "priority", "status"),
            show="headings"
        )

        tree.heading("title", text="عنوان")
        tree.heading("category", text="دسته بندی")
        tree.heading("date", text="تاریخ")
        tree.heading("priority", text="اولویت")
        tree.heading("status", text="وضعیت")

        tree.column("title", width=300, anchor=CENTER)

        tree.column("category", width=170, anchor=CENTER)

        tree.column("date", width=170, anchor=CENTER)

        tree.column("priority", width=120, anchor=CENTER)

        tree.column("status", width=180, anchor=CENTER)

        scroll = Scrollbar(show_window)
        scroll.pack(side=RIGHT, fill=Y)

        tree.config(yscrollcommand=scroll.set)

        scroll.config(command=tree.yview)

        tree.pack(side=LEFT, fill=BOTH, expand=True)

        cursor.execute(
            "SELECT title,category,data,priority,status FROM tasks"
        )

        rows = cursor.fetchall()

        count = 0

        for row in rows:

            if count % 2 == 0:
                tree.insert("", END, values=row, tags=("even",))
            else:
                tree.insert("", END, values=row, tags=("odd",))

            count += 1

        tree.tag_configure("even", background="#F8F8FF")
        tree.tag_configure("odd", background="#E8EAF6")

def search_task():

    def search():

        title = entry_title.get()

        search_window = Toplevel(window)
        search_window.title("نتیجه جستجو")
        search_window.geometry("1000x500")

        tree = ttk.Treeview(
            search_window,
            columns=("title", "category", "date", "priority", "status"),
            show="headings"
        )

        tree.heading("title", text="عنوان")
        tree.heading("category", text="دسته بندی")
        tree.heading("date", text="تاریخ")
        tree.heading("priority", text="اولویت")
        tree.heading("status", text="وضعیت")
        tree.column("title", width=300, anchor=CENTER)
        tree.column("category", width=170, anchor=CENTER)
        tree.column("date", width=170, anchor=CENTER)
        tree.column("priority", width=120, anchor=CENTER)
        tree.column("status", width=180, anchor=CENTER)

        scroll = Scrollbar(search_window)
        scroll.pack(side=RIGHT, fill=Y)

        tree.config(yscrollcommand=scroll.set)

        scroll.config(command=tree.yview)

        tree.pack(side=LEFT, fill=BOTH, expand=True)

        cursor.execute(
            "SELECT title,category,data,priority,status FROM tasks WHERE title=?",
            (title,)
        )

        rows = cursor.fetchall()

        if rows:
            count = 0

            for row in rows:

                if count % 2 == 0:
                    tree.insert("", END, values=row, tags=("even",))
                else:
                    tree.insert("", END, values=row, tags=("odd",))

                count += 1

            tree.tag_configure("even", background="#F8F8FF")
            tree.tag_configure("odd", background="#E8EAF6")
        else:
            messagebox.showwarning("خطا", "کاری با این عنوان پیدا نشد.")

    task_window = Toplevel(window)
    task_window.title("جستجوی کار")
    task_window.geometry("500x280")
    task_window.config(bg="#E8EAF6")
    task_window.resizable(False, False)
    task_window.grab_set()

    main_frame = Frame(
        task_window,
        bg="white",
        bd=2,
        relief="groove"
    )

    main_frame.pack(fill="both", expand=True, padx=20, pady=20)

    Label(
        main_frame,
        text="عنوان کار",
        font=("B Titr", 11),
        bg="white"
    ).grid(row=0, column=0, padx=15, pady=25, sticky="e")

    entry_title = Entry(
        main_frame,
        font=("B Nazanin", 12),
        width=28
    )

    entry_title.grid(row=0, column=1, padx=15, pady=25)

    Button(
        main_frame,
        text="🔍 جستجو",
        command=search,
        bg="indigo",
        fg="white",
        font=("B Titr", 11),
        width=15,
        cursor="hand2"
    ).grid(row=1, column=0, columnspan=2, pady=25)

def personal_category():

    personal_window = Toplevel(window)
    personal_window.title("کارهای شخصی")
    personal_window.geometry("1000x500")

    tree = ttk.Treeview(personal_window,
    columns=("title", "date", "priority", "status"),
    show="headings")

    tree.heading("title", text="عنوان")
    tree.heading("date", text="تاریخ")
    tree.heading("priority", text="اولویت")
    tree.heading("status", text="وضعیت")
    tree.column("title", width=300, anchor=CENTER)
    tree.column("date", width=180, anchor=CENTER)
    tree.column("priority", width=150, anchor=CENTER)
    tree.column("status", width=180, anchor=CENTER)

    scroll = Scrollbar(personal_window)
    scroll.pack(side=RIGHT, fill=Y)

    tree.config(yscrollcommand=scroll.set)

    scroll.config(command=tree.yview)

    tree.pack(side=LEFT, fill=BOTH, expand=True)

    cursor.execute("SELECT title,data,priority,status FROM tasks WHERE category=?", ("شخصی",))

    rows = cursor.fetchall()

    count = 0

    for row in rows:
        if count % 2 == 0:
            tree.insert("", END, values=row, tags=("even",))
        else:
            tree.insert("", END, values=row, tags=("odd",))
        count += 1

    tree.tag_configure("even", background="#F8F8FF")
    tree.tag_configure("odd", background="#E8EAF6")

def study_category():

    study_window = Toplevel(window)
    study_window.title("کارهای درسی")
    study_window.geometry("1000x500")

    tree = ttk.Treeview(study_window,
                        columns=("title", "date", "priority", "status"),
                        show="headings")

    tree.heading("title", text="عنوان")
    tree.heading("date", text="تاریخ")
    tree.heading("priority", text="اولویت")
    tree.heading("status", text="وضعیت")
    tree.column("title", width=300, anchor=CENTER)
    tree.column("date", width=180, anchor=CENTER)
    tree.column("priority", width=120, anchor=CENTER)
    tree.column("status", width=180, anchor=CENTER)

    scroll = Scrollbar(study_window)
    scroll.pack(side=RIGHT, fill=Y)

    tree.config(yscrollcommand=scroll.set)

    scroll.config(command=tree.yview)

    tree.pack(side=LEFT, fill=BOTH, expand=True)

    cursor.execute("SELECT title,data,priority,status FROM tasks WHERE category=?", ("درسی",))

    rows = cursor.fetchall()

    count = 0

    for row in rows:

        if count % 2 == 0:
            tree.insert("", END, values=row, tags=("even",))
        else:
            tree.insert("", END, values=row, tags=("odd",))

        count += 1

    tree.tag_configure("even", background="#F8F8FF")
    tree.tag_configure("odd", background="#E8EAF6")

def work_category():

    work_window = Toplevel(window)
    work_window.title("کارهای کاری")
    work_window.geometry("1000x500")

    tree = ttk.Treeview(work_window,
                        columns=("title", "date", "priority", "status"),
                        show="headings")

    tree.heading("title", text="عنوان")
    tree.heading("date", text="تاریخ")
    tree.heading("priority", text="اولویت")
    tree.heading("status", text="وضعیت")
    tree.column("title", width=300, anchor=CENTER)
    tree.column("date", width=180, anchor=CENTER)
    tree.column("priority", width=120, anchor=CENTER)
    tree.column("status", width=180, anchor=CENTER)

    scroll = Scrollbar(work_window)
    scroll.pack(side=RIGHT, fill=Y)

    tree.config(yscrollcommand=scroll.set)

    scroll.config(command=tree.yview)

    tree.pack(side=LEFT, fill=BOTH, expand=True)

    cursor.execute("SELECT title,data,priority,status FROM tasks WHERE category=?", ("کاری",))

    rows = cursor.fetchall()

    count = 0

    for row in rows:

        if count % 2 == 0:
            tree.insert("", END, values=row, tags=("even",))
        else:
            tree.insert("", END, values=row, tags=("odd",))

        count += 1

    tree.tag_configure("even", background="#F8F8FF")
    tree.tag_configure("odd", background="#E8EAF6")

def done_tasks_report():

    done_window = Toplevel(window)
    done_window.title("کارهای انجام شده")
    done_window.geometry("1000x500")

    tree = ttk.Treeview(done_window,
    columns=("title","category","date","priority"),
    show="headings")

    tree.heading("title", text="عنوان")
    tree.heading("category", text="دسته بندی")
    tree.heading("date", text="تاریخ")
    tree.heading("priority", text="اولویت")
    tree.column("title", width=300, anchor=CENTER)
    tree.column("category", width=170, anchor=CENTER)
    tree.column("date", width=170, anchor=CENTER)
    tree.column("priority", width=120, anchor=CENTER)

    scroll = Scrollbar(done_window)
    scroll.pack(side=RIGHT, fill=Y)

    tree.config(yscrollcommand=scroll.set)

    scroll.config(command=tree.yview)

    tree.pack(side=LEFT, fill=BOTH, expand=True)

    cursor.execute(
        "SELECT title,category,data,priority FROM tasks WHERE status=?",
        ("انجام شده",)
    )

    rows = cursor.fetchall()

    count = 0

    for row in rows:

        if count % 2 == 0:
            tree.insert("", END, values=row, tags=("even",))
        else:
            tree.insert("", END, values=row, tags=("odd",))

        count += 1

    tree.tag_configure("even", background="#F8F8FF")
    tree.tag_configure("odd", background="#E8EAF6")


def undone_tasks_report():

    undone_window = Toplevel(window)
    undone_window.title("کارهای انجام نشده")
    undone_window.geometry("1000x500")

    tree = ttk.Treeview(undone_window,
    columns=("title","category","date","priority"),
    show="headings")

    tree.heading("title", text="عنوان")
    tree.heading("category", text="دسته بندی")
    tree.heading("date", text="تاریخ")
    tree.heading("priority", text="اولویت")
    tree.column("title", width=300, anchor=CENTER)
    tree.column("category", width=170, anchor=CENTER)
    tree.column("date", width=170, anchor=CENTER)
    tree.column("priority", width=120, anchor=CENTER)

    scroll = Scrollbar(undone_window)
    scroll.pack(side=RIGHT, fill=Y)

    tree.config(yscrollcommand=scroll.set)

    scroll.config(command=tree.yview)

    tree.pack(side=LEFT, fill=BOTH, expand=True)

    cursor.execute(
        "SELECT title,category,data,priority FROM tasks WHERE status=?",
        ("انجام نشده",)
    )

    rows = cursor.fetchall()

    count = 0

    for row in rows:

        if count % 2 == 0:
            tree.insert("", END, values=row, tags=("even",))
        else:
            tree.insert("", END, values=row, tags=("odd",))

        count += 1

    tree.tag_configure("even", background="#F8F8FF")
    tree.tag_configure("odd", background="#E8EAF6")


def exit_program():
    conn.close()
    window.destroy()

bg_image = PhotoImage(file="back.png")
bg_label = Label(window, image=bg_image, width=800, height=800)
bg_label.pack(fill=BOTH, expand=True,side=TOP)

cursor.execute("SELECT COUNT(*) FROM tasks")
total_tasks = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='انجام شده'")
done_tasks = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='انجام نشده'")
undone_tasks = cursor.fetchone()[0]

stats = Label(
    window,
text=f"📊 آمار سامانه\n"
     f"──────\n"
     f"📋 کل کارها: {total_tasks}\n"
     f"✅ انجام شده: {done_tasks}\n"
     f"❌ انجام نشده: {undone_tasks}",
    font=("B Nazanin", 12,"bold"),
    bg="#F8F9FA",
    fg="black",
    bd=2,
    highlightbackground="indigo",
    highlightthickness=2,
    relief="groove",
    padx=15,
    pady=10,
    justify="right"
)

stats.place(x=25, y=100)

menubar = Menu(window)
window.configure(menu=menubar)

# منوی کارها
task_menu = Menu(menubar , tearoff=0)
task_menu.add_command(label="افزودن کار" , command=create_task)
task_menu.add_command(label="ویرایش کار" , command=edit_task)
task_menu.add_command(label="حذف کار" , command=delete_task)
task_menu.add_command(label="نمایش همه کارها", command=show_tasks)
task_menu.add_command(label="جستجوی کار", command=search_task)
menubar.add_cascade(label="کارها", menu=task_menu)

# منوی دسته‌بندی
category_menu = Menu(menubar , tearoff=0)
category_menu.add_command(label="شخصی" , command=personal_category)
category_menu.add_command(label="درسی" , command=study_category)
category_menu.add_command(label="کاری" , command=work_category)
menubar.add_cascade(label="دسته‌بندی", menu=category_menu)

# منوی گزارش
report_menu = Menu(menubar , tearoff=0)
report_menu.add_command(label="کارهای انجام شده" , command=done_tasks_report)
report_menu.add_command(label="کارهای انجام نشده" , command=undone_tasks_report)
menubar.add_cascade(label="گزارش", menu=report_menu)

# منوی خروج
exit_menu = Menu(menubar , tearoff=0)
exit_menu.add_command(label="خروج" , command=exit_program)
menubar.add_cascade(label="خروج", menu=exit_menu)



window.mainloop()