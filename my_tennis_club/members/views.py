from django.http import HttpResponse
from django.template import loader
from .models import Member


# Display all members
def members(request):
    mymembers = Member.objects.all()

    template = loader.get_template('all_members.html')

    context = {
        'mymembers': mymembers,
    }

    return HttpResponse(template.render(context, request))


# Display details of one member
def details(request, id):
    mymember = Member.objects.get(id=id)

    template = loader.get_template('details.html')

    context = {
        'mymember': mymember,
    }

    return HttpResponse(template.render(context, request))