from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.template.loader import render_to_string
from .models import Resume, Education, Experience, Skill
from .forms import RegisterForm, LoginForm, ResumeForm, EducationForm, ExperienceForm, SkillForm
import io

# ─── AUTH ────────────────────────────────────────────────────────────────────

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Account created! Start building your resume.')
        return redirect('dashboard')
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = LoginForm(request, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')


# ─── DASHBOARD ───────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    resumes = Resume.objects.filter(user=request.user).order_by('-last_updated')
    return render(request, 'dashboard.html', {'resumes': resumes})


# ─── RESUME CRUD ─────────────────────────────────────────────────────────────

@login_required
def resume_create(request):
    form = ResumeForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        resume = form.save(commit=False)
        resume.user = request.user
        resume.save()
        messages.success(request, 'Resume created! Now add your details.')
        return redirect('resume_edit', pk=resume.pk)
    return render(request, 'resume/create.html', {'form': form})


@login_required
def resume_edit(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    resume_form = ResumeForm(request.POST or None, instance=resume)
    if request.method == 'POST' and resume_form.is_valid():
        resume_form.save()
        messages.success(request, 'Resume updated.')
        return redirect('resume_edit', pk=pk)

    edu_form = EducationForm()
    exp_form = ExperienceForm()
    skill_form = SkillForm()

    context = {
        'resume': resume,
        'resume_form': resume_form,
        'edu_form': edu_form,
        'exp_form': exp_form,
        'skill_form': skill_form,
        'educations': resume.educations.all(),
        'experiences': resume.experiences.all(),
        'skills': resume.skills.all(),
    }
    return render(request, 'resume/edit.html', context)


@login_required
def resume_delete(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        resume.delete()
        messages.success(request, 'Resume deleted.')
        return redirect('dashboard')
    return render(request, 'resume/confirm_delete.html', {'resume': resume})


@login_required
def resume_preview(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    context = {
        'resume': resume,
        'user': request.user,
        'educations': resume.educations.all().order_by('-start_date'),
        'experiences': resume.experiences.all().order_by('-start_date'),
        'skills': resume.skills.all(),
    }
    return render(request, 'resume/preview.html', context)


@login_required
def resume_pdf(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    context = {
        'resume': resume,
        'user': request.user,
        'educations': resume.educations.all().order_by('-start_date'),
        'experiences': resume.experiences.all().order_by('-start_date'),
        'skills': resume.skills.all(),
    }
    html_string = render_to_string('resume/pdf_template.html', context)
    
    try:
        from weasyprint import HTML
        pdf_file = HTML(string=html_string).write_pdf()
        response = HttpResponse(pdf_file, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{resume.resume_title}.pdf"'
        return response
    except Exception as e:
        messages.error(request, f'PDF generation requires WeasyPrint system dependencies. Please install them or use the print-to-PDF option from the preview page.')
        return redirect('resume_preview', pk=pk)


# ─── EDUCATION ───────────────────────────────────────────────────────────────

@login_required
def education_add(request, resume_pk):
    resume = get_object_or_404(Resume, pk=resume_pk, user=request.user)
    form = EducationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        edu = form.save(commit=False)
        edu.resume = resume
        edu.save()
        messages.success(request, 'Education added.')
    return redirect('resume_edit', pk=resume_pk)


@login_required
def education_delete(request, pk):
    edu = get_object_or_404(Education, pk=pk, resume__user=request.user)
    resume_pk = edu.resume.pk
    edu.delete()
    messages.success(request, 'Education removed.')
    return redirect('resume_edit', pk=resume_pk)


# ─── EXPERIENCE ──────────────────────────────────────────────────────────────

@login_required
def experience_add(request, resume_pk):
    resume = get_object_or_404(Resume, pk=resume_pk, user=request.user)
    form = ExperienceForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        exp = form.save(commit=False)
        exp.resume = resume
        exp.save()
        messages.success(request, 'Experience added.')
    return redirect('resume_edit', pk=resume_pk)


@login_required
def experience_delete(request, pk):
    exp = get_object_or_404(Experience, pk=pk, resume__user=request.user)
    resume_pk = exp.resume.pk
    exp.delete()
    messages.success(request, 'Experience removed.')
    return redirect('resume_edit', pk=resume_pk)


# ─── SKILLS ──────────────────────────────────────────────────────────────────

@login_required
def skill_add(request, resume_pk):
    resume = get_object_or_404(Resume, pk=resume_pk, user=request.user)
    form = SkillForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        skill = form.save(commit=False)
        skill.resume = resume
        skill.save()
        messages.success(request, 'Skill added.')
    return redirect('resume_edit', pk=resume_pk)


@login_required
def skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk, resume__user=request.user)
    resume_pk = skill.resume.pk
    skill.delete()
    messages.success(request, 'Skill removed.')
    return redirect('resume_edit', pk=resume_pk)
