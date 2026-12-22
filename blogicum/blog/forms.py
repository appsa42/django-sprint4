from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Comment, Post

User = get_user_model()


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ('author',)
        widgets = {
            'pub_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pub_date'].required = False

    def clean_pub_date(self):
        pub_date = self.cleaned_data.get('pub_date')
        now = timezone.now()

        if not pub_date:
            if self.instance and self.instance.pk and self.instance.pub_date:
                return self.instance.pub_date
            return now

        if (
            self.instance
            and self.instance.pk
            and 'pub_date' not in self.changed_data
        ):
            return pub_date

        if pub_date < now - timezone.timedelta(minutes=1):
            raise ValidationError(
                'Дата и время публикации не могут быть в прошлом.'
            )

        return pub_date


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
