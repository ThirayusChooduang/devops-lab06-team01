\# LAB06: Continuous Integration with GitHub Actions



\## 0. บทบาทและหน้าที่ของสมาชิก



| สมาชิก | บทบาท | ฟังก์ชันที่รับผิดชอบ | งานเพิ่มเติม |
|---|---|---|---|
| Member 1 | Maintainer | factorial(n) | สร้าง Repository ตั้ง Ruleset และ Merge PR |
| Member 2 | Scribe | average(numbers) | รวบรวมคำตอบและทำ Breaker (4.1) |
| Member 3 | CI Keeper | percent(part, whole) | สร้าง CI Workflow และทำ X (4.2) |
| Member 4 | Log Reader | maximum(numbers) | สรุป Workflow Runs และทำ Y (4.2) |



\## 1. การทำงานของ Continuous Integration



\### 1.1 Exit Code และผลการทดสอบ


- Exit Code 0 หมายถึงโปรแกรมทำงานสำเร็จและการทดสอบผ่าน
- Exit Code ที่ไม่ใช่ 0 หมายถึงเกิดข้อผิดพลาดหรือการทดสอบไม่ผ่าน
- GitHub Actions ใช้ผลการทดสอบเพื่อตัดสินว่า CI ผ่านหรือไม่ผ่าน



\### 1.2 การทำงานของ GitHub Actions



1\. นักพัฒนาส่ง Pull Request

2\. GitHub Actions เริ่มทำงานอัตโนมัติ

3\. Checkout โค้ดจาก Repository

4\. ติดตั้ง Python และ Dependencies

5\. รันคำสั่ง pytest

6\. แสดงผลการทดสอบผ่านหรือไม่ผ่าน



\## 2. การตั้งค่า CI Workflow



ไฟล์ Workflow: `.github/workflows/ci.yml`



ใช้ GitHub Actions เพื่อติดตั้ง Python และรัน pytest อัตโนมัติเมื่อมีการ Push หรือ Pull Request เข้า main



\## 3. สรุปผลการทำงาน GitHub Actions



จากการตรวจสอบหน้า GitHub Actions พบว่ามี Workflow Runs ทั้งหมด 28 ครั้ง แบ่งเป็นการทำงานสำเร็จ 26 ครั้ง และไม่สำเร็จ 2 ครั้ง



รายการที่ไม่สำเร็จ:

1\. Run #11 เป็นการทดสอบ Breaker โดยตั้งใจแก้ไขโค้ดให้เกิดข้อผิดพลาด เพื่อดูว่า CI สามารถตรวจจับปัญหาได้หรือไม่

2\. Run #18 เกิดจากฟังก์ชัน square เรียกใช้ multiply แต่ใน main มีการเปลี่ยนชื่อเป็น times ทำให้ทดสอบไม่ผ่าน



ผลการแก้ไข:

สมาชิกได้แก้ไขฟังก์ชัน square ให้เรียกใช้ times แทน multiply จากนั้นทดสอบใหม่จนผ่านทั้งหมด และ Merge PR #16 สำเร็จ



\## 4. สรุปสถานการณ์การทดสอบ



\### 4.1 Breaker



มีการแก้ไขฟังก์ชัน add ให้คำนวณผิดโดยตั้งใจ เพื่อทดสอบว่า CI สามารถตรวจจับข้อผิดพลาดได้ หลังจากนั้นแก้ไขโค้ดกลับให้ถูกต้องและทดสอบจนผ่าน



\### 4.2 การเปลี่ยนชื่อฟังก์ชันและการแก้ไขปัญหา



มีการเปลี่ยนชื่อ multiply เป็น times ทำให้ฟังก์ชัน square ที่เรียก multiply เกิดปัญหา CI ไม่ผ่าน จึงแก้ไขให้เรียก times และส่ง Pull Request ใหม่จน CI ผ่าน



\### 4.3 Require branches to be up to date before merging



เป็นการกำหนดให้ Branch ที่จะ Merge ต้องอัปเดตให้ทันกับ Branch main ก่อน ช่วยลดปัญหาความขัดแย้งของโค้ด แต่อาจทำให้ต้องอัปเดต Branch และทดสอบซ้ำบ่อยขึ้น



\## 5. สรุปผลการทำงานของกลุ่ม


สมาชิกทุกคนร่วมกันพัฒนาโปรแกรม แบ่งหน้าที่สร้างฟังก์ชัน ทดสอบโค้ด ตรวจสอบ Pull Request และแก้ไขข้อผิดพลาด โดยใช้ GitHub Actions ช่วยตรวจสอบโค้ดอัตโนมัติก่อน Merge เข้า main

## 6. ประวัติการทำงาน Git

### 6.1 Git Log

ใช้คำสั่ง `git log --oneline --graph --all` เพื่อแสดงประวัติ Commit และการ Merge ของสมาชิกใน Repository

### 6.2 Git Shortlog

ใช้คำสั่ง `git shortlog -sn HEAD` เพื่อสรุปจำนวน Commit ของผู้พัฒนาแต่ละคน

ผลการตรวจสอบพบว่า ThirayusChooduang มีจำนวน 29 Commits





