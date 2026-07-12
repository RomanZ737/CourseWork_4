from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.db.models import Count, Q
from history.models import History
from mailing.models import Mailing


class StatsView(LoginRequiredMixin, TemplateView):
    template_name = 'stats/stats.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        is_manager = user.groups.filter(name='Managers').exists()

        # Определяем фильтры для запросов
        if is_manager:
            history_filter = {}
            mailing_filter = {}
        else:
            history_filter = {'mailing__owner': user}
            mailing_filter = {'owner': user}

        # Статистика по попыткам отправки
        history_qs = History.objects.filter(**history_filter)
        total_attempts = history_qs.count()
        successful = history_qs.filter(status='success').count()
        failed = history_qs.filter(status='failed').count()
        unique_recipients = history_qs.filter(status='success').values('recipient').distinct().count()
        total_sent = successful  # или history_qs.filter(status='success').count()

        # Статистика по рассылкам
        mailings = Mailing.objects.filter(**mailing_filter)
        total_mailings = mailings.count()
        active_mailings = mailings.filter(status='started').count()
        finished_mailings = mailings.filter(status='finished').count()
        paused_mailings = mailings.filter(status='paused').count()

        # Детализация по каждой рассылке
        mailing_stats = []
        for mailing in mailings:
            attempts = History.objects.filter(mailing=mailing)
            mailing_stats.append({
                'mailing': mailing,
                'total': attempts.count(),
                'success': attempts.filter(status='success').count(),
                'failed': attempts.filter(status='failed').count(),
            })

        context.update({
            'total_attempts': total_attempts,
            'successful': successful,
            'failed': failed,
            'unique_recipients': unique_recipients,
            'total_mailings': total_mailings,
            'active_mailings': active_mailings,
            'finished_mailings': finished_mailings,
            'paused_mailings': paused_mailings,
            'total_sent': total_sent,
            'mailing_stats': mailing_stats,
            'is_manager': is_manager,
        })
        return context