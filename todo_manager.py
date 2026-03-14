tasks = []
 
def show_menu():
    print("\n欢迎使用待办事项管理器！")
    print("1. 添加任务")
    print("2. 查看任务")
    print("3. 标记完成")
    print("4. 删除任务")
    print("5. 退出")

def add_task():
    task_name = input("请输入任务名称：").strip()
    if task_name:
        tasks.append({"name": task_name, "completed": False})
        print(f"任务 '{task_name}' 添加成功！")
    else:
        print("任务名称不能为空！")

def view_tasks():
    if not tasks:
        print("暂无任务！")
        return
    print("\n=== 任务列表 ===")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["completed"] else " "
        print(f"{i}. [{status}] {task['name']}")

def mark_completed():
    view_tasks()
    if not tasks:
        return
    try:
        index = int(input("请输入要标记完成的任务编号：")) - 1
        if 0 <= index < len(
            tasks[index]["completed"] = True
            print(f"任务 '{tasks[index]['name']}' 已标记为完成！")
        else:
            print("无效的任务编号！")
    except ValueError:
        print("请输入有效的数字！")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        index = int(input("请输入要删除的任务编号：")) - 1
        if 0 <= index < len(tasks):
            deleted_task = tasks.pop(index)
            print(f"任务 '{deleted_task['name']}' 已删除！")
        else:
            print("无效的任务编号！")
    except ValueError:
        print("请输入有效的数字！")

def main():
    while True:
        show_menu()
        try:
            choice = input("请选择操作（1-5）：").strip()
            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                mark_completed()
            elif choice == "4":
                delete_task()
            elif choice == "5":
                print("感谢使用，再见！")
                break
            else:
                print("无效选择，请输入1-5之间的数字！")
        except Exception as e:
            print(f"发生错误：{e}")

if __name__ == "__main__":
    main()
