class DailyTaskOrganizer:
    def __init__(self):
        self.checklist = []
        self.completed_tasks = []
        self.incomplete_tasks = []
    
    def create_checklist(self):
        """Create the initial checklist at the start of the day"""
        print("\n" + "="*50)
        print("CREATE YOUR DAILY CHECKLIST")
        print("="*50)
        print("Enter tasks one by one. Type 'done' when finished.\n")
        
        task_number = 1
        while True:
            task = input(f"Task {task_number}: ").strip()
            if task.lower() == 'done':
                break
            if task:  # Only add non-empty tasks
                self.checklist.append(task)
                task_number += 1
        
        print(f"\n✓ Checklist created with {len(self.checklist)} tasks")
    
    def review_tasks(self):
        """Review and categorize tasks at the end of the day"""
        if not self.checklist:
            print("\nNo tasks to review. Please create a checklist first.")
            return
        
        print("\n" + "="*50)
        print("REVIEW AND CATEGORIZE TASKS")
        print("="*50)
        print("For each task, enter 'y' if completed, 'n' if incomplete.\n")
        
        for i, task in enumerate(self.checklist, 1):
            while True:
                status = input(f"Task {i}: {task}\nCompleted? (y/n): ").strip().lower()
                if status in ['y', 'n']:
                    if status == 'y':
                        self.completed_tasks.append(task)
                        print(f"  → Moved to: COMPLETED\n")
                    else:
                        self.incomplete_tasks.append(task)
                        print(f"  → Moved to: INCOMPLETE\n")
                    break
                else:
                    print("Please enter 'y' or 'n'")
        
        self.checklist = []  # Clear the initial checklist
        print("✓ All tasks have been categorized!\n")
    
    def show_summary(self):
        """Display a summary of completed and incomplete tasks"""
        print("\n" + "="*50)
        print("DAILY TASK SUMMARY")
        print("="*50)
        
        print(f"\n✅ COMPLETED TASKS ({len(self.completed_tasks)}):")
        if self.completed_tasks:
            for i, task in enumerate(self.completed_tasks, 1):
                print(f"  {i}. {task}")
        else:
            print("  No completed tasks yet.")
        
        print(f"\n❌ INCOMPLETE TASKS ({len(self.incomplete_tasks)}):")
        if self.incomplete_tasks:
            for i, task in enumerate(self.incomplete_tasks, 1):
                print(f"  {i}. {task}")
        else:
            print("  No incomplete tasks. Great job!")
        
        total_tasks = len(self.completed_tasks) + len(self.incomplete_tasks)
        if total_tasks > 0:
            completion_rate = (len(self.completed_tasks) / total_tasks) * 100
            print(f"\n📊 COMPLETION RATE: {completion_rate:.1f}%")
    
    def run(self):
        """Main program loop"""
        print("="*50)
        print("DAILY TASK ORGANIZER")
        print("="*50)
        print("Organize your tasks into completed and incomplete categories.")
        
        while True:
            print("\n" + "-"*30)
            print("MAIN MENU")
            print("-"*30)
            print("1. Create daily checklist (morning)")
            print("2. Review and categorize tasks (evening)")
            print("3. Show daily summary")
            print("4. Clear all data")
            print("5. Exit")
            
            choice = input("\nSelect an option (1-5): ").strip()
            
            if choice == '1':
                self.create_checklist()
            elif choice == '2':
                self.review_tasks()
            elif choice == '3':
                self.show_summary()
            elif choice == '4':
                self.checklist = []
                self.completed_tasks = []
                self.incomplete_tasks = []
                print("\n✓ All data cleared!")
            elif choice == '5':
                print("\nThank you for using Daily Task Organizer. Goodbye!")
                break
            else:
                print("\nInvalid choice. Please select 1-5.")

# Run the program
if __name__ == "__main__":
    organizer = DailyTaskOrganizer()
    organizer.run()