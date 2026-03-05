import psycopg2
from datetime import datetime

class ProjectStore:
    def __init__(self):
        self.conn = psycopg2.connect(
            host="localhost",
            database="hardware_jarvis",
            user="jarvis_user",
            password="jarvis_password"
        )

    def create_project(self, project_name: str, description: str) -> int:
        # Create new project
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO projects (name, description, created_at) VALUES (%s, %s, %s) RETURNING id",
            (project_name, description, datetime.now())
        )
        project_id = cur.fetchone()[0]
        self.conn.commit()
        return project_id

    def add_firmware_version(self, project_id: int, firmware_file: str, version: str) -> bool:
        # Add firmware version to project
        cur = self.conn.cursor()
        try:
            cur.execute(
                "INSERT INTO firmware_versions (project_id, file_path, version, created_at) VALUES (%s, %s, %s, %s)",
                (project_id, firmware_file, version, datetime.now())
            )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Firmware version error: {e}")
            return False

    def add_test_run(self, project_id: int, test_name: str, result: bool) -> bool:
        # Add test run to project
        cur = self.conn.cursor()
        try:
            cur.execute(
                "INSERT INTO test_runs (project_id, test_name, passed, created_at) VALUES (%s, %s, %s, %s)",
                (project_id, test_name, result, datetime.now())
            )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Test run error: {e}")
            return False

    def get_project_history(self, project_id: int) -> dict:
        # Get project history
        cur = self.conn.cursor()
        cur.execute(
            "SELECT * FROM firmware_versions WHERE project_id = %s ORDER BY created_at DESC",
            (project_id,)
        )
        firmware_versions = cur.fetchall()
        
        cur.execute(
            "SELECT * FROM test_runs WHERE project_id = %s ORDER BY created_at DESC",
            (project_id,)
        )
        test_runs = cur.fetchall()
        
        return {
            "firmware_versions": firmware_versions,
            "test_runs": test_runs
        }