from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse

from admin_panel.decorators.superuser import superuser_required
from users.models import User


@superuser_required
def user_block_view(request, pk):
    user = get_object_or_404(User, pk=pk)

    if user.pk == request.user.pk:
        messages.error(request, 'You cannot block your own profile!')
        return redirect('admin_panel:admin_user_list')

    user.is_active = not user.is_active
    user.save()

    if user.is_active:
        messages.success(request, f'Profile "{user.full_name}" is active!')
    else:
        messages.success(request, f'Profile "{user.full_name}" is inactive!')

    referer = request.META.get('HTTP_REFERER', reverse('admin_panel:admin_panel'))
    return redirect(referer)
