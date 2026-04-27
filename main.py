import os
import csv
import json
class FileManager:
    def __init__(self, filename):
        self.filename = filename
    
    def check_file(self):
        print("Checking file...")
        file_exists = os.path.exists(self.filename)
        if file_exists:
          print(f"File found: {self.filename}")
        else:
          print(f"Error: {self.filename} not found. Please download the file from LMS.")
        return file_exists
    
    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if not os.path.exists(folder):
           os.makedirs(folder)
           print(f"Output folder created: {folder}")
        else:
           print(f"Output folder already exists: {folder}")
        
    
class DataLoader:
   def __init__(self, filename):
      self.filename = filename
      self.students = []

   def load(self):
      try:
        with open(self.filename, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.students = list(reader) 
            print("Loading data...")
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        
      except FileNotFoundError:
        print(f"Error: The file '{self.filename}' was not found. Please check the filename.")
        return []
      
   def preview(self, n=5):
      print(f"First {n} rows:")
      for s in self.students[:n]:
        print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")


class DataAnalyser:
    def __init__(self, students):
       self.students=students
       self.result={}

    def analyse(self):
       country_counts={}
       for s in self.students:
        country=s['country']
        if country in country_counts:
            country_counts[country]+=1
        else:
            country_counts[country]=1
       top_3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]
       self.result = {
            "title": "Country Analysis",
            "total_countries": len(country_counts),
            "top_3_countries": top_3,
            "all_counts": country_counts}
       return self.result
    
    def print_results(self):
       print("-"*30)
       print("Students by Country")
       print("-"*30)
       print(f"Total countries: {self.result['total_countries']}")
       print("Top 3 Countries:")
       for i, (name, count) in enumerate(self.result['top_3_countries'], 1):
         print(f"{i}. {name}: {count}")
       print("-" * 30)


class ResultSaver:
   def  __init__(self, result, output_path):
      self.result=result
      self.output_path=output_path

   def save_json(self):
      try:
          with open(self.output_path, 'w') as f:
            json.dump(self.result, f, indent=4)
          print(f"Result saved to {self.output_path}")
      except Exception as e: 
          print(f"Error saving file: {e}")


fm=FileManager('students.csv')
if not fm.check_file(): 
   print('Stopping program.')
   exit()
fm.create_output_folder()

dl = DataLoader('students.csv')
dl.load()
dl.preview()

analyser = DataAnalyser(dl.students)
analyser.analyse()
analyser.print_results()

saver = ResultSaver(analyser.result, 'output/result.json')
saver.save_json()