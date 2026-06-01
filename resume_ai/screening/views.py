from django.shortcuts import render

# Create your views here.
from .forms import ResumeForm
from .models import Resume
from .resume_parser import extract_text

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

JOB_DESCRIPTION = """
Python Django SQL HTML CSS JavaScript React API Machine Learning
"""

def index(request):
    score = None

    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)

        if form.is_valid():
            resume_obj = form.save()

            resume_file = resume_obj.resume.path

            with open(resume_file, 'rb') as pdf:
                resume_text = extract_text(pdf)

            documents = [JOB_DESCRIPTION, resume_text]

            cv = CountVectorizer()
            matrix = cv.fit_transform(documents)

            similarity = cosine_similarity(matrix)[0][1]

            score = round(similarity * 100, 2)

            resume_obj.score = score
            resume_obj.save()

            return render(request, 'index.html', {
                'form': ResumeForm(),
                'score': score
            })

    else:
        form = ResumeForm()

    return render(request, 'index.html', {
        'form': form,
        'score': score
    })

