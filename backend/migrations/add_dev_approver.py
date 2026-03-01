"""
Add dev user as approver for development mode
"""

from sqlalchemy import text
import sys
sys.path.insert(0, ".")

from app.core.database import engine

def add_dev_approver():
    """Add dev user (user_id=0) as an approver"""
    with engine.connect() as conn:
        # Check if dev user already exists as approver
        result = conn.execute(text(
            'SELECT id FROM consult."咨询量导出审批人" WHERE user_id = 0'
        ))
        if result.fetchone():
            print('Dev user (user_id=0) already exists as approver')
        else:
            # Add dev user as approver
            conn.execute(text(
                'INSERT INTO consult."咨询量导出审批人" (user_id, user_name, real_name, is_active) VALUES (0, \'dev\', \'开发免登录用户\', true)'
            ))
            conn.commit()
            print('Dev user (user_id=0) added as approver')
        
        # List all approvers
        result = conn.execute(text(
            'SELECT id, user_id, user_name, real_name, is_active FROM consult."咨询量导出审批人"'
        ))
        print('\nCurrent approvers:')
        for row in result:
            print(f'  id={row[0]}, user_id={row[1]}, user_name={row[2]}, real_name={row[3]}, is_active={row[4]}')


if __name__ == "__main__":
    add_dev_approver()
