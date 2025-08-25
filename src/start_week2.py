"""
Week 2 Execution Starter
Initializes Week 2 execution and starts with the first critical task
"""

import sys
import os
from datetime import datetime

# Add src to path for imports
sys.path.append(os.path.dirname(__file__))

from week2_execution import Week2Execution, TaskPriority, TaskStatus


def main():
    """Start Week 2 execution"""
    print("🚀 Starting Week 2 Execution")
    print("=" * 50)
    
    # Initialize Week 2 execution system
    week2 = Week2Execution()
    
    # Display Week 2 overview
    print("\n📋 Week 2 Overview:")
    print(f"  Total Tasks: {len(week2.tasks)}")
    print(f"  Estimated Hours: {sum(t.estimated_hours for t in week2.tasks)}")
    print(f"  Critical Tasks: {len(week2.get_critical_tasks())}")
    print(f"  High Priority Tasks: {len([t for t in week2.tasks if t.priority == TaskPriority.HIGH])}")
    
    # Display ready tasks
    ready_tasks = week2.get_ready_tasks()
    print(f"\n✅ Ready to Start: {len(ready_tasks)} tasks")
    
    for task in ready_tasks:
        print(f"  - {task.title} ({task.priority.value}, {task.estimated_hours}h)")
    
    # Display critical tasks
    critical_tasks = week2.get_critical_tasks()
    print(f"\n🔥 Critical Tasks: {len(critical_tasks)}")
    
    for task in critical_tasks:
        status_icon = "✅" if task.status == TaskStatus.COMPLETED else "⏳" if task.status == TaskStatus.IN_PROGRESS else "🔒" if task.status == TaskStatus.BLOCKED else "⏸️"
        print(f"  {status_icon} {task.title} ({task.status.value})")
    
    # Start with the first critical task that's ready
    critical_ready = [t for t in critical_tasks if t.status == TaskStatus.NOT_STARTED and t in ready_tasks]
    
    if critical_ready:
        first_task = critical_ready[0]
        print(f"\n🎯 Starting first critical task: {first_task.title}")
        
        if week2.start_task(first_task.id):
            print(f"✅ Successfully started: {first_task.title}")
            print(f"   Description: {first_task.description}")
            print(f"   Success Criteria:")
            for criterion in first_task.success_criteria:
                print(f"     - {criterion}")
        else:
            print(f"❌ Failed to start: {first_task.title}")
    else:
        print("\n⚠️ No critical tasks ready to start")
        
        # Start with any ready task
        if ready_tasks:
            first_task = ready_tasks[0]
            print(f"🎯 Starting first ready task: {first_task.title}")
            
            if week2.start_task(first_task.id):
                print(f"✅ Successfully started: {first_task.title}")
            else:
                print(f"❌ Failed to start: {first_task.title}")
    
    # Display current progress
    summary = week2.get_week2_summary()
    print(f"\n📊 Current Progress:")
    print(f"  Completed: {summary['week2_summary']['completed_tasks']}/{summary['week2_summary']['total_tasks']}")
    print(f"  In Progress: {summary['week2_summary']['in_progress_tasks']}")
    print(f"  Blocked: {summary['week2_summary']['blocked_tasks']}")
    print(f"  Completion Rate: {summary['week2_summary']['completion_rate']:.1f}%")
    
    print(f"\n🎉 Week 2 execution initialized successfully!")
    print(f"📁 Data stored in: {week2.week2_dir}")
    
    return week2


if __name__ == "__main__":
    main()
