from django.shortcuts import render

# Create your views here.

from django.views.generic import View

from django.http import JsonResponse



class AboutMeView(View):

    def get(self,request,*args,**kwargs):

        data={
                "name": "sona vadakkan",
                "role": "student",
                "experience": "nil",
                "email": "sonavadakkan@example.com",
                "location": "Kerala, India",
                "summary": "Passionate trainer focused on real-world Django and full-stack development."
            }
        return JsonResponse(data)
    

class SkillsView(View):

    def get(self,request,*args,**kwargs):

        data={
            "skills": [
                {"name": "Python", "level": "Advanced"},
                {"name": "Django", "level": "Advanced"},
                {"name": "Django REST Framework", "level": "Advanced"},
                {"name": "React", "level": "Intermediate"},
                {"name": "MySQL", "level": "Advanced"},
                {"name": "PostgreSQL", "level": "Intermediate"}
            ]
            }
        return JsonResponse(data)
    
class EducationView(View):

    def get(self,request,*args,**kwargs):

        data={
            "education": [
                {
                "degree": "Bca",
                "specialization": "Computer Science",
                "institution": "XYZ Engineering College",
                "year": "2023"
                },
                {
                "degree": "Higher Secondary",
                "specialization": "Computer Science",
                "institution": "LF Higher Secondary School",
                "year": "2018"
                }
            ]
            }
        return JsonResponse(data)
    
class HobbiesView(View):

    def get(self,request,*args,**kwargs):

        data={
            "hobbies": [
                "Teaching & Mentoring",
                "Building Side Projects",
                "cooking",
                "gardening",
                "video creation"
            ]
            }
        
        return JsonResponse(data)
    
class ProjectView(View):

    def get(self,request,*args,**kwargs):

        data={
            "projects": [
                {
                "title": "emergency vehicle sound detection",
                "tech_stack": ["Django", "DRF", "HTML", "Bootstrap"],
                "description": "detect the sound when the emergency vehicle came the traffic ."
                },
                {
                "title": "drawsiness detection system",
                "tech_stack": ["Django REST Framework", "React"],
                "description": " to check the driver drawsiness."
                },
                {
                "title": "prognossis link",
                "tech_stack": ["Django", "React"],
                "description": "to detect heart,cancer,bp desease ."
                }
            ]
            }
        return JsonResponse(data)
    
class ContactView(View):

    def get(self,request,*args,**kwargs):

        data ={

            "name":"sona",
            "age":"22",
            "address":"vadakkan house thiruvenkidom guruvayoor",
            "pincode":"680101",
            "phone":"9526249585"
        }

        return JsonResponse(data)
  


