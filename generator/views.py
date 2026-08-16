from django.http import FileResponse
from django.shortcuts import render

from .models import UniversityLogo, Submission
from .pdf import create_cover_pdf


def home(request):
    universities = UniversityLogo.objects.filter(active=True)

    if request.method == "POST":
        university_id = request.POST.get("university", "").strip()
        custom_university_name = request.POST.get(
            "custom_university_name", ""
        ).strip()
        submitted_by_name = request.POST.get("submitted_by_name", "").strip()
        roll = request.POST.get("roll", "").strip()
        submitted_to_name = request.POST.get("submitted_to_name", "").strip()
        title = request.POST.get("title", "").strip()
        email = request.POST.get("email", "").strip()
        custom_logo = request.FILES.get("custom_logo")

        university = None

        # "custom" means the user is using their own university name/logo.
        if university_id and university_id != "custom":
            university = UniversityLogo.objects.filter(
                id=university_id,
                active=True,
            ).first()

        # If custom mode is selected, ignore the saved university selection.
        if university_id == "custom":
            university = None
        else:
            # A custom university name/logo should always be allowed to work
            # even if the browser submitted an empty university value.
            if custom_university_name:
                university = None

        submission = Submission.objects.create(
            university=university,
            custom_university_name=custom_university_name,
            custom_logo=custom_logo,
            submitted_by_name=submitted_by_name,
            roll=roll,
            submitted_to_name=submitted_to_name,
            title=title,
            email=email or None,
        )

        pdf_buffer = create_cover_pdf(submission)

        return FileResponse(
            pdf_buffer,
            as_attachment=True,
            filename="assignment_cover.pdf",
            content_type="application/pdf",
        )

    return render(
        request,
        "generator/index.html",
        {"universities": universities},
    )
