import requests
from bs4 import BeautifulSoup
import argparse, os, csv, json


def csv_file(grades_data, file_name):
    with open(file_name,'w', newline='', encoding='utf-8') as csvfile:
        headers = list(grades_data[0].keys())
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(grades_data)


def json_file(grades_data, file_name):
    with open(file_name, 'w', encoding='utf-8') as jsonfile:
        json.dump(grades_data, jsonfile, indent=2, ensure_ascii=False)


def calc_stats(grade_data):
    if not grade_data: return
    grades = []
    total_credits = 0
    passed_courses = 0
    creds_recieved = 0
    for g in grade_data:
        grade_val = float(g.get('Note','0'))
        credits = int(g.get('Credits', '0'))
        grades.append(grade_val)
        total_credits += credits
        if g.get('Status', '').lower() == 'bestanden':
            passed_courses += 1
            creds_recieved += credits
    stats = {
        'average_grade': round(sum(grades)/len(grades), 2) if grades else 0,
        'total_credits': total_credits,
        'creds_recieved':creds_recieved,
        'total_courses': len(grade_data),
        'passed_courses': passed_courses,
    }
    return stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--format', choices=['json','csv'], default='json')
    parser.add_argument('--output', default='output')
    args = parser.parse_args()
    os.makedirs(args.output, exist_ok=True)

    session = requests.Session()
    try:
        print('Login Page....')
        url = 'https://demo-login.uninow.io/'
        response = session.get(url)
        if response.status_code != 200:
            print('Failed to access the login page')
            return 0
        print('Login Page Successfully accessed')
        print('Finding login form...')
        soup = BeautifulSoup(response.text, 'html.parser')
        login = soup.find('a', href='login.html')
        otp_login = soup.find('a', href='otp-login.html')
        if not login and not otp_login:
            print('Login form not found')
            return 0
        if login:
            print('Login Page Found')
            login_url = 'https://demo-login.uninow.io/login.html'
        else:
            print('OTP Login Page Found')
            login_url = 'https://demo-login.uninow.io/otp-login.html'
        
        print(f'Login URL: {login_url}')
        response = session.get(login_url)
        
        if response.status_code != 200:
            print('Failed to access the login page')
            return 0
        
        soup = BeautifulSoup(response.text, 'html.parser')
        form = soup.find('form')
        print(f"   Action: {form.get('action', 'No action')}")
        print(f"   Method: {form.get('method', 'GET')}")
        
        # Setting up login data
        username_field = form.find('input', {'name': 'username'})
        password_field = form.find('input', {'name': 'password'})
        
        if not username_field or not password_field:
            print('Username or password field not found')
            return 0
        
        user_name = username_field.get('name', 'username')
        pass_word = password_field.get('name', 'password')
       
        # if otp login
        totp_field = form.find('input', {'name': 'totp'})
        if totp_field:
            print('OTP Login Detected')
            t_otp = totp_field.get('name', 'totp')
            login_data = {
                user_name: 'student-otp',
                pass_word: 'password123',
                t_otp: 'JBSWY3DPEHPK3PXP'
            }
        else:
            print('Normal Login Detected')
            login_data = {
                user_name: 'student',
                pass_word: 'password123'
            }

        # submit login form
        login_action = form.get('action', '/api/login')
        if login_action.startswith('/'):
            login_action = url + login_action

        print(f"Submitting to: {login_action}")
        print(f"Login data: {login_data}")

        response = session.post(login_action, data=login_data)
        print(f"Login response status: {response.status_code}")

        soup = BeautifulSoup(response.text, 'html.parser')
        grades_link = soup.find('a', href='grades.html')

        if not grades_link:
            print('Grades link not found')
            return 0
        
        print(f" Found Grades link: {grades_link.text}")

        grades_url = "https://demo-login.uninow.io/grades.html"
        response = session.get(grades_url)
        print(f"Grades page response status: {response.status_code}")
        if response.status_code != 200:
            print(f"Failed to access grades page. Status: {response.status_code}")
            return 1
        
        #Extracting grade scores
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table')
        if table is None:
            print("No table found on grades page; cannot extract data.")
            return 0

        headers = []
        header_row = table.find('thead')
        if header_row:
            headers = [th.text.strip() for th in header_row.find_all('th')]
        else:
            first_row = table.find('tr')   #if no thead, use first row as headers
            if first_row:
                headers = [td.text.strip() for td in first_row.find_all(['td', 'th'])]
        
        grades_data =[]
        rows = table.find_all('tr')[1:] if header_row else table.find_all('tr')[1:]
        
        for i, row in enumerate(rows,1):
            targets = row.find_all(['td','th'])
            if targets:
                row_data = [t.text.strip() for t in targets]
                if len(row_data) >= len(headers):
                    grade_data = {}
                    for j, header in enumerate(headers):
                        if j < len(row_data):
                            grade_data[header] = row_data[j]

                    if any(value for value in grade_data.values() if value.strip()):
                        grades_data.append(grade_data)
        l = len(grades_data)
        for i, grade in enumerate(grades_data[:l]):  

            print(f"\n Entry {i+1}: {grade}")

        stats = calc_stats(grades_data)
        print(f"\nSTATISTICS:")
        print(f"Gesamtdurchschnitt: {stats['average_grade']}")
        print(f"Credits Erhalten: {stats['creds_recieved']} / {stats['total_credits']}")
        print(f"Bestandene Prüfungen: {stats['passed_courses']} / {stats['total_courses']}")
        

        #saving data to csv or json file
        if args.format == 'csv':
            grade_file = os.path.join(args.output, 'output.csv')
            csv_file(grades_data, grade_file)
            print('csv file successful')
        else:
            grade_file = os.path.join(args.output, 'output.json')
            json_file(grades_data, grade_file)
            print('json file successful')

        return 1
    except Exception as e:
        print(f"Error: {e}")
        return 0
    
if __name__ == "__main__":
    exit(main())