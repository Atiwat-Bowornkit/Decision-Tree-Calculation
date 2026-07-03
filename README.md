# โปรแกรมคำนวณ Decision Tree (Decision Tree Calculator & PDF Walkthrough)

ชุดเครื่องมือภาษา Python สำหรับคำนวณค่าสถานะต่างๆ ในการสร้างต้นไม้ตัดสินใจ (Decision Tree) สำหรับ Machine Learning โดยแบ่งโปรแกรมออกเป็น 2 ไฟล์ตามการใช้งาน:

---

## 1. โปรแกรมคำนวณหลักแบบโต้ตอบ (โจทย์ทั่วไป)
*   **ชื่อไฟล์:** [decision_tree_calc.py](file:///home/paipu/Project/decision_tree_cal/decision_tree_calc.py)
*   **จุดเด่น:** สามารถคำนวณค่าของข้อมูลใดๆ ก็ได้ตามที่ผู้ใช้ป้อน โดยแสดงการแทนค่าสูตรทีละขั้นตอนอย่างละเอียด
*   **ฟีเจอร์:**
    1.  คำนวณค่า **Entropy (เอนโทรปี)**
    2.  คำนวณค่า **Gini Impurity (ดัชนีจินี)**
    3.  คำนวณประเมินการแตกกิ่ง (Split Evaluation)
        *   **Information Gain (IG)** (นิยมใช้ใน ID3)
        *   **Split Information** และ **Gain Ratio** (นิยมใช้ใน C4.5)
        *   **Gini Gain** (นิยมใช้ใน CART)

### วิธีรันโปรแกรมคำนวณทั่วไป
```bash
python3 decision_tree_calc.py
```

---

## 2. โปรแกรมวิเคราะห์และเฉลยการบ้านอิงตามไฟล์ PDF บทเรียน
*   **ชื่อไฟล์:** [weather_decision_tree.py](file:///home/paipu/Project/decision_tree_cal/weather_decision_tree.py)
*   **จุดเด่น:** ถูกสร้างมาเพื่อทำงานกับชุดข้อมูล **Play Tennis (Weather Dataset 14 Instances)** ที่อยู่ในการบรรยายในไฟล์ `Ch03-Decision Tree.pdf` โดยเฉพาะ
*   **ฟีเจอร์:**
    1.  **ดูตารางข้อมูลทั้งหมด (Play Tennis Dataset):** แสดงผล 14 แถว 5 คอลัมน์ที่ใช้อ้างอิง
    2.  **ดูขั้นตอนการเลือก Root Node ของสไลด์:** แสดงผลการเปรียบเทียบการหาค่า Information Gain (IG) ระหว่าง Outlook, Temperature, Humidity และ Windy จนได้ Outlook เป็นรากต้นไม้
    3.  **ชี้พิกัดจุดพิมพ์ผิด (Typo) ในสไลด์หน้า 26:** อธิบายวิเคราะห์และแสดงกฎกติกาที่ถูกต้องของต้นไม้ตัดสินใจ
    4.  **เฉลยคำตอบการบ้านท้ายบท (Assignment):** คำนวณหาค่า IG ของ Attributes ทั้งหมดและสร้างโมเดลต้นไม้ตัดสินใจพร้อมวิเคราะห์และสรุปกฎแบบ If-Then โดยละเอียดเมื่อกำหนดให้แตกกิ่งด้วย **Temperature** เป็นโหนดรากแรกสุด
    5.  **ระบบทดลองพยากรณ์ผลลัพธ์ (Custom Predictor):** ผู้ใช้สามารถคลิกกรอกลักษณะสภาพอากาศ เพื่อให้โปรแกรมจำลองทิศทางการวิ่งบนโมเดลต้นไม้ตัดสินใจของ PDF และโมเดลการบ้านท้ายบท แล้วพยากรณ์ว่า "จะเล่นเทนนิสหรือไม่"

### วิธีรันโปรแกรมบทเรียนและเฉลยการบ้าน
```bash
python3 weather_decision_tree.py
```

---

## สูตรที่ใช้ในการคำนวณ

### 1. Entropy (เอนโทรปี)
$$H(S) = - \sum_{i=1}^{c} p_i \log_2(p_i)$$

### 2. Gini Impurity (ดัชนีจินี)
$$Gini(S) = 1 - \sum_{i=1}^{c} p_i^2$$

### 3. Information Gain (เกนความรู้)
$$IG(Parent, Children) = H(Parent) - \sum_{j=1}^{k} \frac{N_{child\_j}}{N_{parent}} H(Child\_j)$$

### 4. Gain Ratio (อัตราส่วนการได้เกน)
$$SplitInfo(Parent, Children) = - \sum_{j=1}^{k} \frac{N_{child\_j}}{N_{parent}} \log_2\left(\frac{N_{child\_j}}{N_{parent}}\right)$$
$$GainRatio(Parent, Children) = \frac{IG(Parent, Children)}{SplitInfo(Parent, Children)}$$
