#!/usr/bin/env python3
import math
import sys

# ANSI Colors for beautiful terminal output
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

# The Play Tennis (Weather) Dataset from the PDF Ch03-Decision Tree.pdf
DATASET = [
    {"no": 1, "outlook": "sunny", "temp": "hot", "humidity": "high", "windy": False, "play": "no"},
    {"no": 2, "outlook": "sunny", "temp": "hot", "humidity": "high", "windy": True, "play": "no"},
    {"no": 3, "outlook": "overcast", "temp": "hot", "humidity": "high", "windy": False, "play": "yes"},
    {"no": 4, "outlook": "rainy", "temp": "mild", "humidity": "high", "windy": False, "play": "yes"},
    {"no": 5, "outlook": "rainy", "temp": "cool", "humidity": "normal", "windy": False, "play": "yes"},
    {"no": 6, "outlook": "rainy", "temp": "cool", "humidity": "normal", "windy": True, "play": "no"},
    {"no": 7, "outlook": "overcast", "temp": "cool", "humidity": "normal", "windy": True, "play": "yes"},
    {"no": 8, "outlook": "sunny", "temp": "mild", "humidity": "high", "windy": False, "play": "no"},
    {"no": 9, "outlook": "sunny", "temp": "mild", "humidity": "normal", "windy": False, "play": "yes"},
    {"no": 10, "outlook": "rainy", "temp": "mild", "humidity": "normal", "windy": False, "play": "yes"},
    {"no": 11, "outlook": "sunny", "temp": "mild", "humidity": "normal", "windy": True, "play": "yes"},
    {"no": 12, "outlook": "overcast", "temp": "mild", "humidity": "high", "windy": True, "play": "yes"},
    {"no": 13, "outlook": "overcast", "temp": "hot", "humidity": "normal", "windy": False, "play": "yes"},
    {"no": 14, "outlook": "rainy", "temp": "mild", "humidity": "high", "windy": True, "play": "no"},
]

def print_header(title):
    print(f"\n{BLUE}{BOLD}{'=' * 65}{RESET}")
    print(f"{CYAN}{BOLD}  {title}{RESET}")
    print(f"{BLUE}{BOLD}{'=' * 65}{RESET}")

def print_dataset(data):
    """
    Displays the dataset in a formatted table
    """
    print(f"\n{BOLD}{'No.':<4} | {'Outlook':<10} | {'Temperature':<11} | {'Humidity':<8} | {'Windy':<5} | {'Play':<4}{RESET}")
    print("-" * 60)
    for r in data:
        # Highlight Yes/No
        play_color = GREEN if r["play"] == "yes" else RED
        play_str = f"{play_color}{r['play'].upper()}{RESET}"
        
        # Format windy
        windy_str = "True" if r["windy"] else "False"
        
        print(f"{r['no']:<4} | {r['outlook'].capitalize():<10} | {r['temp'].capitalize():<11} | {r['humidity'].capitalize():<8} | {windy_str:<5} | {play_str:<4}")
    print("-" * 60)
    
    # Print target class counts
    yes_c = sum(1 for r in data if r["play"] == "yes")
    no_c = len(data) - yes_c
    print(f"สรุป: ข้อมูลทั้งหมด N = {len(data)} (Play=Yes: {GREEN}{yes_c}{RESET}, Play=No: {RED}{no_c}{RESET})")

def compute_entropy_with_steps(data, node_name=""):
    total = len(data)
    if total == 0:
        return 0.0, "N = 0, Entropy = 0.0"
    
    yes_count = sum(1 for r in data if r["play"].lower() == "yes")
    no_count = total - yes_count
    
    p_yes = yes_count / total
    p_no = no_count / total
    
    terms = []
    vals = []
    entropy_val = 0.0
    
    if yes_count > 0:
        term_yes = p_yes * math.log2(p_yes)
        entropy_val -= term_yes
        terms.append(f"({yes_count}/{total} * log2({yes_count}/{total}))")
        vals.append(f"({p_yes:.4f} * {math.log2(p_yes):.4f})")
    else:
        terms.append("0")
        vals.append("0")
        
    if no_count > 0:
        term_no = p_no * math.log2(p_no)
        entropy_val -= term_no
        terms.append(f"({no_count}/{total} * log2({no_count}/{total}))")
        vals.append(f"({p_no:.4f} * {math.log2(p_no):.4f})")
    else:
        terms.append("0")
        vals.append("0")
        
    step_str = f"Entropy({node_name}) = - [ " + " + ".join(terms) + " ]\n"
    step_str += f"                = - [ " + " + ".join(vals) + " ]\n"
    
    term_evals = []
    if yes_count > 0:
        term_evals.append(f"({(p_yes * math.log2(p_yes)):.4f})")
    else:
        term_evals.append("0")
    if no_count > 0:
        term_evals.append(f"({(p_no * math.log2(p_no)):.4f})")
    else:
        term_evals.append("0")
        
    step_str += f"                = - [ " + " + ".join(term_evals) + " ]\n"
    step_str += f"                = {entropy_val:.4f}"
    
    return entropy_val, step_str

def calculate_ig_steps(data, attribute):
    parent_entropy_val, parent_step = compute_entropy_with_steps(data, "Parent")
    total_len = len(data)
    
    # Group by attribute values
    groups = {}
    for r in data:
        val = r[attribute]
        if val not in groups:
            groups[val] = []
        groups[val].append(r)
        
    weighted_entropy_sum = 0.0
    group_info_list = []
    
    for val, subset in sorted(groups.items()):
        n_sub = len(subset)
        weight = n_sub / total_len
        sub_entropy_val, sub_step = compute_entropy_with_steps(subset, f"{attribute}={val}")
        weighted_entropy = weight * sub_entropy_val
        weighted_entropy_sum += weighted_entropy
        
        group_info_list.append({
            "val": val,
            "count": n_sub,
            "weight": weight,
            "entropy": sub_entropy_val,
            "step": sub_step
        })
        
    ig = parent_entropy_val - weighted_entropy_sum
    
    explanation = f"การคำนวณ IG ของคุณลักษณะ '{attribute}':\n"
    explanation += f"  - Entropy(Parent) = {parent_entropy_val:.4f}\n"
    for g in group_info_list:
        explanation += f"  - สำหรับ {attribute} = {g['val']} (N = {g['count']}, น้ำหนัก = {g['count']}/{total_len} = {g['weight']:.4f}):\n"
        indented_step = "\n".join("      " + line for line in g['step'].split("\n"))
        explanation += indented_step + "\n"
        
    explanation += f"\n  แทนค่าสูตร Information Gain:\n"
    explanation += f"  IG({attribute}) = Entropy(Parent) - Σ ( w_i * Entropy(Child_i) )\n"
    terms = [f"({g['count']}/{total_len} * {g['entropy']:.4f})" for g in group_info_list]
    explanation += f"  IG({attribute}) = {parent_entropy_val:.4f} - [ " + " + ".join(terms) + " ]\n"
    weighted_terms_vals = [f"({g['weight']:.4f} * {g['entropy']:.4f})" for g in group_info_list]
    explanation += f"                  = {parent_entropy_val:.4f} - [ " + " + ".join(weighted_terms_vals) + " ]\n"
    explanation += f"                  = {parent_entropy_val:.4f} - {weighted_entropy_sum:.4f}\n"
    explanation += f"                  = {BLUE}{BOLD}{ig:.4f}{RESET}\n"
    
    return ig, explanation, group_info_list

def run_pdf_root_nodes():
    print_header("ขั้นตอนการหาโหนดราก (Root Node) ตามสไลด์หน้า 12-19")
    print(f"คำนวณค่าเกนความรู้ (Information Gain: IG) ของ Attributes ทุกตัวเพื่อหาตัวเลือกที่ดีที่สุดในการสร้างโหนดราก\n")
    
    # 1. Parent Node Entropy
    p_entropy, p_step = compute_entropy_with_steps(DATASET, "Parent (Play Tennis)")
    print(f"{YELLOW}1) คำนวณเอนโทรปีของโหนดแม่ (Parent Node):{RESET}")
    print(p_step)
    print("-" * 65)
    
    # 2. Calculate IG for Outlook, Temperature, Humidity, Windy
    attributes = ["outlook", "temp", "humidity", "windy"]
    igs = {}
    for attr in attributes:
        ig, explanation, _ = calculate_ig_steps(DATASET, attr)
        igs[attr] = ig
        print(f"\n{YELLOW}คำนวณเอนโทรปีกลุ่มย่อยและเกนความรู้สำหรับ Attribute: {attr.upper()}{RESET}")
        print(explanation)
        print("-" * 65)
        
    # 3. Summary
    print(f"\n{GREEN}{BOLD}=== สรุปการเปรียบเทียบ Information Gain (IG) ==={RESET}")
    for attr, val in igs.items():
        attr_display = "Outlook (สภาพภูมิอากาศ)" if attr == "outlook" else \
                       "Temperature (อุณหภูมิ)" if attr == "temp" else \
                       "Humidity (ความชื้น)" if attr == "humidity" else \
                       "Windy (ลมแรง)"
        print(f"  - IG({attr_display}) = {BOLD}{val:.4f}{RESET}")
    
    best_attr = max(igs, key=igs.get)
    print(f"\n{GREEN}เนื่องจาก {BOLD}Outlook{RESET} มีค่า Information Gain สูงที่สุด ({igs['outlook']:.4f})")
    print(f"จึงถูกเลือกให้เป็น {BLUE}{BOLD}โหนดราก (Root Node){RESET} ของโมเดลต้นไม้ตัดสินใจ! (ตรงตามสไลด์หน้า 19)")

def run_pdf_rules_and_typo():
    print_header("โมเดลต้นไม้ตัดสินใจ และกฎเงื่อนไข (IF-THEN) จาก PDF")
    
    print(f"{YELLOW}ลักษณะโครงสร้างของต้นไม้หลังจากคำนวณเสร็จสิ้น (ตามสไลด์หน้า 20-25):{RESET}")
    
    tree_ascii = """
                 [ Outlook ]
                /     |     \\
       Sunny   /  Overcast  \\   Rainy
              /       |      \\
        [ Humidity ]  [ YES ]  [ Windy ]
         /      \\              /     \\
   High / Normal \\      False / True  \\
       /          \\          /         \\
    [ NO ]      [ YES ]   [ YES ]     [ NO ]
    """
    print(tree_ascii)
    print("-" * 65)
    
    print(f"\n{YELLOW}ข้อสังเกตจุดผิดพลาด (Typo) ในสไลด์การสอนหน้า 26:{RESET}")
    print(f"ในสไลด์หน้า 26 ระบุโหนดกฎดังนี้:")
    print(f"  {RED}1. IF Outlook = overcast THEN play = yes  (ถูกต้อง){RESET}")
    print(f"  {RED}2. IF Outlook = rainy AND Windy = False THEN play = yes  (ถูกต้อง){RESET}")
    print(f"  {RED}3. IF Outlook = rainy AND Windy = True THEN play = no  (ถูกต้อง){RESET}")
    print(f"  {RED}4. IF Outlook = sunny AND Humidity = high THEN play = yes  (ผิดพลาด! ในสไลด์พิมพ์ผิด){RESET}")
    print(f"  {RED}5. IF Outlook = sunny AND Humidity = normal THEN play = no  (ผิดพลาด! ในสไลด์พิมพ์ผิด){RESET}")
    
    print(f"\n{GREEN}{BOLD}การวิเคราะห์ความถูกต้องตามตารางข้อมูลจริง (เทียบกับข้อมูล Instances 1, 2, 8, 9, 11):{RESET}")
    print("  * หาก Outlook = sunny และ Humidity = high (ข้อมูลเคสที่ 1, 2, 8):")
    print("    - ทุกกรณีค่า Play เป็น 'no' ดังนั้น กฎข้อ 4 ที่ถูกต้องควรเป็น: " + f"{GREEN}play = no{RESET}")
    print("  * หาก Outlook = sunny และ Humidity = normal (ข้อมูลเคสที่ 9, 11):")
    print("    - ทุกกรณีค่า Play เป็น 'yes' ดังนั้น กฎข้อ 5 ที่ถูกต้องควรเป็น: " + f"{GREEN}play = yes{RESET}")
    
    print(f"\n{GREEN}{BOLD}กฎที่ถูกต้องสมบูรณ์ (Corrected IF-THEN Rules):{RESET}")
    print(f"  1. {BOLD}IF{RESET} Outlook = overcast {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  2. {BOLD}IF{RESET} Outlook = rainy {BOLD}AND{RESET} Windy = False {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  3. {BOLD}IF{RESET} Outlook = rainy {BOLD}AND{RESET} Windy = True {BOLD}THEN{RESET} Play = {RED}NO{RESET}")
    print(f"  4. {BOLD}IF{RESET} Outlook = sunny {BOLD}AND{RESET} Humidity = High {BOLD}THEN{RESET} Play = {RED}NO{RESET}")
    print(f"  5. {BOLD}IF{RESET} Outlook = sunny {BOLD}AND{RESET} Humidity = Normal {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")

def run_assignment_solver():
    print_header("เฉลยการบ้านท้ายบท (Assignment: Root Node = Temperature)")
    print(f"{YELLOW}โจทย์: แสดงวิธีทำในการคำนวณหาค่า IG ของแต่ละ Attributes เพื่อสร้างต้นไม้ตัดสินใจ")
    print(f"โดยกำหนดให้เริ่มแตกกิ่งโดยใช้คุณลักษณะ {BOLD}Temperature{RESET} เป็นอันดับแรก พร้อมสรุปกฎที่ได้{RESET}\n")
    
    print(f"{BOLD}[ขั้นตอนที่ 1] แตกกิ่งโดยใช้ Temperature{RESET}")
    print(f"กิ่งของ Temperature แบ่งเป็น 3 ค่า: Hot, Cool, Mild")
    
    # ----------------------------------------------------
    # Branch 1: Temperature = Hot
    # ----------------------------------------------------
    print(f"\n{BLUE}{BOLD}=== กิ่งที่ 1: Temperature = Hot ==={RESET}")
    hot_data = [r for r in DATASET if r["temp"] == "hot"]
    print("ตารางข้อมูลย่อยที่อยู่ในกิ่งนี้ (N = 4):")
    print_dataset(hot_data)
    
    print(f"\nคำนวณหารายการที่จะแตกกิ่งถัดไปสำหรับกลุ่มย่อย Temperature=Hot:")
    hot_p_entropy, _ = compute_entropy_with_steps(hot_data, "Temp=Hot Parent")
    print(f"  - เอนโทรปีเริ่มต้นของกิ่งนี้: H(Temp=Hot) = {hot_p_entropy:.4f}")
    
    # Test sub-splits: outlook, humidity, windy
    hot_igs = {}
    for attr in ["outlook", "humidity", "windy"]:
        ig, explanation, _ = calculate_ig_steps(hot_data, attr)
        hot_igs[attr] = ig
        print(f"\n -> คำนวณ IG ของ Attribute '{attr}' ภายใต้ Temperature = Hot:")
        print(explanation)
        
    print(f"\n{CYAN}สรุปการเลือกการแตกกิ่งภายใต้ Temperature = Hot:{RESET}")
    for attr, val in hot_igs.items():
        print(f"  - IG({attr}) = {val:.4f}")
    print(f"  เลือก {GREEN}{BOLD}Outlook{RESET} เนื่องจากมีเกนความรู้สูงที่สุด ({hot_igs['outlook']:.4f})")
    print(f"  - เมื่อ Outlook = sunny -> ผลลัพธ์คือ {RED}Play = NO{RESET} (ข้อมูลแถวที่ 1, 2)")
    print(f"  - เมื่อ Outlook = overcast -> ผลลัพธ์คือ {GREEN}Play = YES{RESET} (ข้อมูลแถวที่ 3, 13)")
    print(f"  * ผลลัพธ์ของกิ่งนี้บริสุทธิ์ 100% แล้ว หยุดแตกกิ่งได้ *")
    
    # ----------------------------------------------------
    # Branch 2: Temperature = Cool
    # ----------------------------------------------------
    print(f"\n{BLUE}{BOLD}=== กิ่งที่ 2: Temperature = Cool ==={RESET}")
    cool_data = [r for r in DATASET if r["temp"] == "cool"]
    print("ตารางข้อมูลย่อยที่อยู่ในกิ่งนี้ (N = 3):")
    print_dataset(cool_data)
    
    cool_p_entropy, _ = compute_entropy_with_steps(cool_data, "Temp=Cool Parent")
    print(f"  - เอนโทรปีเริ่มต้นของกิ่งนี้: H(Temp=Cool) = {cool_p_entropy:.4f}")
    
    cool_igs = {}
    for attr in ["outlook", "humidity", "windy"]:
        # If attribute has only one unique value, IG is 0
        vals = set(r[attr] for r in cool_data)
        if len(vals) <= 1:
            cool_igs[attr] = 0.0
            print(f"\n -> คำนวณ IG ของ Attribute '{attr}': มีค่าเพียงคลาสเดียว ({vals}) ไม่สามารถแบ่งข้อมูลได้อีก (IG = 0.0000)")
            continue
        ig, explanation, _ = calculate_ig_steps(cool_data, attr)
        cool_igs[attr] = ig
        print(f"\n -> คำนวณ IG ของ Attribute '{attr}' ภายใต้ Temperature = Cool:")
        print(explanation)
        
    print(f"\n{CYAN}สรุปการเลือกการแตกกิ่งภายใต้ Temperature = Cool:{RESET}")
    for attr, val in cool_igs.items():
        print(f"  - IG({attr}) = {val:.4f}")
    print(f"  เนื่องจาก {GREEN}{BOLD}Outlook และ Windy{RESET} มีค่า IG สูงสุดเท่ากัน (0.2516)")
    print(f"  ในที่นี้ขอเลือกแตกกิ่งด้วย {BOLD}Outlook{RESET} (หรือ Windy ก็จะให้กฎจำนวนเท่ากัน):")
    print(f"  - เมื่อ Outlook = overcast -> ผลลัพธ์คือ {GREEN}Play = YES{RESET} (ข้อมูลแถวที่ 7)")
    print(f"  - เมื่อ Outlook = rainy -> มีข้อมูล 2 แถว ( Play=Yes และ Play=No ) ต้องแตกกิ่งต่อด้วย {BOLD}Windy{RESET}")
    print(f"    - ถ้า Windy = False -> {GREEN}Play = YES{RESET} (แถวที่ 5)")
    print(f"    - ถ้า Windy = True -> {RED}Play = NO{RESET} (แถวที่ 6)")
    print(f"  * ผลลัพธ์ของกิ่งนี้บริสุทธิ์ 100% แล้ว หยุดแตกกิ่งได้ *")
    
    # ----------------------------------------------------
    # Branch 3: Temperature = Mild
    # ----------------------------------------------------
    print(f"\n{BLUE}{BOLD}=== กิ่งที่ 3: Temperature = Mild ==={RESET}")
    mild_data = [r for r in DATASET if r["temp"] == "mild"]
    print("ตารางข้อมูลย่อยที่อยู่ในกิ่งนี้ (N = 7):")
    print_dataset(mild_data)
    
    mild_p_entropy, _ = compute_entropy_with_steps(mild_data, "Temp=Mild Parent")
    print(f"  - เอนโทรปีเริ่มต้นของกิ่งนี้: H(Temp=Mild) = {mild_p_entropy:.4f}")
    
    mild_igs = {}
    for attr in ["outlook", "humidity", "windy"]:
        ig, explanation, _ = calculate_ig_steps(mild_data, attr)
        mild_igs[attr] = ig
        print(f"\n -> คำนวณ IG ของ Attribute '{attr}' ภายใต้ Temperature = Mild:")
        print(explanation)
        
    print(f"\n{CYAN}สรุปการเลือกการแตกกิ่งภายใต้ Temperature = Mild:{RESET}")
    for attr, val in mild_igs.items():
        print(f"  - IG({attr}) = {val:.4f}")
    print(f"  เลือก {GREEN}{BOLD}Humidity{RESET} เนื่องจากมีเกนความรู้สูงที่สุด ({mild_igs['humidity']:.4f})")
    print(f"  - เมื่อ Humidity = normal -> ผลลัพธ์คือ {GREEN}Play = YES{RESET} (แถวที่ 9, 10, 11)")
    print(f"  - เมื่อ Humidity = high -> มีข้อมูล 4 แถว (แถวที่ 4, 8, 12, 14) ต้องทำการแยกต่อ:")
    
    # High Humidity subset under Mild Temp
    mild_high_data = [r for r in mild_data if r["humidity"] == "high"]
    print(f"\n    {YELLOW}* แยกโหนดย่อยย่อย: Temperature = mild AND Humidity = high (N = 4)*{RESET}")
    print_dataset(mild_high_data)
    
    sub_igs = {}
    for attr in ["outlook", "windy"]:
        ig, explanation, _ = calculate_ig_steps(mild_high_data, attr)
        sub_igs[attr] = ig
        print(f"\n     -> คำนวณ IG ของ Attribute '{attr}' ภายใต้ (Mild, High):")
        print(explanation)
        
    print(f"\n    สรุปการคัดเลือกย่อย:")
    for attr, val in sub_igs.items():
        print(f"      - IG({attr}) = {val:.4f}")
    print(f"    เลือก {GREEN}{BOLD}Outlook{RESET} เนื่องจากมีค่าเกนสูงสุด ({sub_igs['outlook']:.4f}) เพื่อแตกกิ่งต่อ:")
    print(f"      - เมื่อ Outlook = sunny -> {RED}Play = NO{RESET} (แถวที่ 8)")
    print(f"      - เมื่อ Outlook = overcast -> {GREEN}Play = YES{RESET} (แถวที่ 12)")
    print(f"      - เมื่อ Outlook = rainy -> มีข้อมูล 2 แถว (แถวที่ 4, 14) ต้องแตกต่อด้วย {BOLD}Windy{RESET}:")
    print(f"        - ถ้า Windy = False -> {GREEN}Play = YES{RESET} (แถวที่ 4)")
    print(f"        - ถ้า Windy = True -> {RED}Play = NO{RESET} (แถวที่ 14)")
    
    # ----------------------------------------------------
    # Summary of Rules
    # ----------------------------------------------------
    print(f"\n{GREEN}{BOLD}=== สรุปกฎ IF-THEN จากการบ้านท้ายบท (Temperature Root) ==={RESET}")
    print("โครงสร้างโมเดลต้นไม้ตามการบ้าน:")
    
    temp_tree = """
                         [ Temperature ]
                       /        |        \\
               Hot    /   Cool  |   Mild  \\
                     /          |          \\
             [ Outlook ]   [ Outlook ]    [ Humidity ]
             /         \\    /       \\       /        \\
      Sunny / Overcast  \\  /         \\     /          \\
           /             \\ /           \\  Normal     High
       [ NO ]   [ YES ]  /             \\  [ YES ]     [ Outlook ]
                        /               \\            /     |     \\
                  Overcast             Rainy  Sunny / Overcast  \\ Rainy
                      /                  /         /       |      \\
                  [ YES ]           [ Windy ]   [ NO ]  [ YES ]  [ Windy ]
                                    /       \\                    /       \\
                               False/   True \\              False/   True \\
                                   /         \\                  /         \\
                                [ YES ]    [ NO ]            [ YES ]    [ NO ]
    """
    print(temp_tree)
    print("\nรายการกฎที่ได้:")
    print(f"  1. {BOLD}IF{RESET} Temp = Hot {BOLD}AND{RESET} Outlook = Sunny {BOLD}THEN{RESET} Play = {RED}NO{RESET}")
    print(f"  2. {BOLD}IF{RESET} Temp = Hot {BOLD}AND{RESET} Outlook = Overcast {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  3. {BOLD}IF{RESET} Temp = Cool {BOLD}AND{RESET} Outlook = Overcast {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  4. {BOLD}IF{RESET} Temp = Cool {BOLD}AND{RESET} Outlook = Rainy {BOLD}AND{RESET} Windy = False {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  5. {BOLD}IF{RESET} Temp = Cool {BOLD}AND{RESET} Outlook = Rainy {BOLD}AND{RESET} Windy = True {BOLD}THEN{RESET} Play = {RED}NO{RESET}")
    print(f"  6. {BOLD}IF{RESET} Temp = Mild {BOLD}AND{RESET} Humidity = Normal {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  7. {BOLD}IF{RESET} Temp = Mild {BOLD}AND{RESET} Humidity = High {BOLD}AND{RESET} Outlook = Sunny {BOLD}THEN{RESET} Play = {RED}NO{RESET}")
    print(f"  8. {BOLD}IF{RESET} Temp = Mild {BOLD}AND{RESET} Humidity = High {BOLD}AND{RESET} Outlook = Overcast {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  9. {BOLD}IF{RESET} Temp = Mild {BOLD}AND{RESET} Humidity = High {BOLD}AND{RESET} Outlook = Rainy {BOLD}AND{RESET} Windy = False {BOLD}THEN{RESET} Play = {GREEN}YES{RESET}")
    print(f"  10. {BOLD}IF{RESET} Temp = Mild {BOLD}AND{RESET} Humidity = High {BOLD}AND{RESET} Outlook = Rainy {BOLD}AND{RESET} Windy = True {BOLD}THEN{RESET} Play = {RED}NO{RESET}")
    print("-" * 65)

def custom_predictor():
    print_header("เครื่องมือทำนายผล (Custom Predictor)")
    print("ป้อนลักษณะอากาศเพื่อตรวจสอบการเดินเส้นทางบนต้นไม้และพยากรณ์ผลลัพธ์:")
    
    # 1. Outlook Selection
    print(f"\n{BOLD}1) เลือก Outlook (สภาพภูมิอากาศ):{RESET}")
    print("  1. Sunny")
    print("  2. Overcast")
    print("  3. Rainy")
    while True:
        c1 = input("กรุณาเลือก (1-3): ").strip()
        if c1 == "1":
            outlook = "sunny"
            break
        elif c1 == "2":
            outlook = "overcast"
            break
        elif c1 == "3":
            outlook = "rainy"
            break
        print(f"{RED}กรุณากรอกเฉพาะเลข 1, 2 หรือ 3{RESET}")
        
    # 2. Temperature Selection
    print(f"\n{BOLD}2) เลือก Temperature (อุณหภูมิ):{RESET}")
    print("  1. Hot")
    print("  2. Mild")
    print("  3. Cool")
    while True:
        c2 = input("กรุณาเลือก (1-3): ").strip()
        if c2 == "1":
            temp = "hot"
            break
        elif c2 == "2":
            temp = "mild"
            break
        elif c2 == "3":
            temp = "cool"
            break
        print(f"{RED}กรุณากรอกเฉพาะเลข 1, 2 หรือ 3{RESET}")
        
    # 3. Humidity Selection
    print(f"\n{BOLD}3) เลือก Humidity (ความชื้น):{RESET}")
    print("  1. High")
    print("  2. Normal")
    while True:
        c3 = input("กรุณาเลือก (1-2): ").strip()
        if c3 == "1":
            humidity = "high"
            break
        elif c3 == "2":
            humidity = "normal"
            break
        print(f"{RED}กรุณากรอกเฉพาะเลข 1 หรือ 2{RESET}")
        
    # 4. Windy Selection
    print(f"\n{BOLD}4) เลือก Windy (ลมแรงหรือไม่):{RESET}")
    print("  1. True (มีลมแรง)")
    print("  2. False (ไม่มีลม)")
    while True:
        c4 = input("กรุณาเลือก (1-2): ").strip()
        if c4 == "1":
            windy = True
            break
        elif c4 == "2":
            windy = False
            break
        print(f"{RED}กรุณากรอกเฉพาะเลข 1 หรือ 2{RESET}")
        
    print(f"\n{YELLOW}--- ลักษณะอากาศที่คุณกรอก ---{RESET}")
    print(f"  Outlook = {outlook.capitalize()}")
    print(f"  Temperature = {temp.capitalize()}")
    print(f"  Humidity = {humidity.capitalize()}")
    print(f"  Windy = {windy}")
    print("-" * 45)
    
    # Trace Model 1: Original PDF Tree (Outlook Root)
    print(f"\n{BOLD}โมเดลที่ 1: ต้นไม้แบบดั้งเดิมใน PDF (Outlook Root){RESET}")
    path1 = f"Outlook ({outlook})"
    
    if outlook == "overcast":
        pred1 = "YES"
        path1 += f" -> Overcast -> {GREEN}Play = YES{RESET}"
    elif outlook == "rainy":
        path1 += f" -> Windy ({windy})"
        if windy:
            pred1 = "NO"
            path1 += f" -> True -> {RED}Play = NO{RESET}"
        else:
            pred1 = "YES"
            path1 += f" -> False -> {GREEN}Play = YES{RESET}"
    else: # sunny
        path1 += f" -> Humidity ({humidity})"
        if humidity == "high":
            pred1 = "NO"
            path1 += f" -> High -> {RED}Play = NO{RESET}"
        else:
            pred1 = "YES"
            path1 += f" -> Normal -> {GREEN}Play = YES{RESET}"
            
    print(f"  เส้นทางการตัดสินใจ: {path1}")
    print(f"  คำทำนายโมเดลที่ 1 = " + (f"{GREEN}{BOLD}YES{RESET}" if pred1 == "YES" else f"{RED}{BOLD}NO{RESET}"))
    
    # Trace Model 2: Assignment Tree (Temperature Root)
    print(f"\n{BOLD}โมเดลที่ 2: ต้นไม้ตามการบ้านท้ายบท (Temperature Root){RESET}")
    path2 = f"Temp ({temp})"
    
    if temp == "hot":
        path2 += f" -> Outlook ({outlook})"
        if outlook == "sunny":
            pred2 = "NO"
            path2 += f" -> Sunny -> {RED}Play = NO{RESET}"
        elif outlook == "overcast":
            pred2 = "YES"
            path2 += f" -> Overcast -> {GREEN}Play = YES{RESET}"
        else: # rainy (Note: no instance in data, defaults to Yes or No, let's treat based on tree structure)
            pred2 = "N/A"
            path2 += f" -> Rainy -> {YELLOW}ไม่พบข้อมูลในชุดการเรียนรู้{RESET}"
    elif temp == "cool":
        path2 += f" -> Outlook ({outlook})"
        if outlook == "overcast":
            pred2 = "YES"
            path2 += f" -> Overcast -> {GREEN}Play = YES{RESET}"
        elif outlook == "rainy":
            path2 += f" -> Windy ({windy})"
            if windy:
                pred2 = "NO"
                path2 += f" -> True -> {RED}Play = NO{RESET}"
            else:
                pred2 = "YES"
                path2 += f" -> False -> {GREEN}Play = YES{RESET}"
        else: # sunny (no instance in data)
            pred2 = "N/A"
            path2 += f" -> Sunny -> {YELLOW}ไม่พบข้อมูลในชุดการเรียนรู้{RESET}"
    else: # mild
        path2 += f" -> Humidity ({humidity})"
        if humidity == "normal":
            pred2 = "YES"
            path2 += f" -> Normal -> {GREEN}Play = YES{RESET}"
        else: # high
            path2 += f" -> Outlook ({outlook})"
            if outlook == "sunny":
                pred2 = "NO"
                path2 += f" -> Sunny -> {RED}Play = NO{RESET}"
            elif outlook == "overcast":
                pred2 = "YES"
                path2 += f" -> Overcast -> {GREEN}Play = YES{RESET}"
            else: # rainy
                path2 += f" -> Windy ({windy})"
                if windy:
                    pred2 = "NO"
                    path2 += f" -> True -> {RED}Play = NO{RESET}"
                else:
                    pred2 = "YES"
                    path2 += f" -> False -> {GREEN}Play = YES{RESET}"
                    
    print(f"  เส้นทางการตัดสินใจ: {path2}")
    color_pred2 = f"{GREEN}{BOLD}YES{RESET}" if pred2 == "YES" else f"{RED}{BOLD}NO{RESET}" if pred2 == "NO" else pred2
    print(f"  คำทำนายโมเดลที่ 2 = {color_pred2}")

def main():
    while True:
        print(f"\n{CYAN}{BOLD}=== โปรแกรม Decision Tree อิงบทเรียน Ch03-Decision Tree.pdf ==={RESET}")
        print("1. ดูตารางข้อมูลทั้งหมด (Play Tennis - 14 Instances)")
        print("2. ดูขั้นตอนการคำนวณโหนดราก (Root Node) ตามบทเรียน")
        print("3. ดูโมเดลต้นไม้ตัดสินใจและกฎจาก PDF (พร้อมชี้จุดพิมพ์ผิดในสไลด์)")
        print("4. เฉลยการบ้านท้ายบทอย่างละเอียด (โหนดราก = Temperature)")
        print("5. ทดลองป้อนข้อมูลสภาพอากาศเพื่อพยากรณ์ผลลัพธ์ (Custom Predictor)")
        print("6. ออกจากโปรแกรม")
        
        choice = input(f"{BOLD}กรุณาเลือกเมนู (1-6): {RESET}").strip()
        
        if choice == "1":
            print_header("ตารางข้อมูลการเล่นเทนนิส (Play Tennis Dataset)")
            print_dataset(DATASET)
        elif choice == "2":
            run_pdf_root_nodes()
        elif choice == "3":
            run_pdf_rules_and_typo()
        elif choice == "4":
            run_assignment_solver()
        elif choice == "5":
            custom_predictor()
        elif choice == "6":
            print(f"\n{GREEN}ขอบคุณที่ใช้งานโปรแกรม! สวัสดีครับ/ค่ะ{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}ข้อผิดพลาด: เมนูไม่ถูกต้อง กรุณาเลือก 1-6{RESET}")

if __name__ == "__main__":
    main()
