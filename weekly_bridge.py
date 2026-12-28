"""Link a morning edition to the most recent preceding Sunday issue."""
from datetime import date
from pathlib import Path

BASE = 'https://glamboy77-tech.github.io/sunday-radar/'
ISSUES = Path(__file__).resolve().parent.parent / 'sunday-radar' / 'docs' / 'issues'


def weekly_bridge(date_str, issues=ISSUES):
    try:
        morning = date.fromisoformat(date_str.replace('.', '-'))
    except ValueError:
        morning = None
    url = BASE
    label = '썬데이레이다'
    if morning:
        url += f'?morning={morning.isoformat()}'
        for page in sorted(issues.glob('????-??-??/index.html'), reverse=True):
            try:
                issue = date.fromisoformat(page.parent.name)
            except ValueError:
                continue
            if issue < morning and issue.weekday() == 6:
                url = f'{BASE}issues/{issue.isoformat()}/'
                label += f' {issue.month}월 {issue.day}일호'
                break
    return (f'<p class="weekly-bridge">한 주를 가볍게 돌아보는 '
            f'<a href="{url}" rel="noopener noreferrer">{label}</a></p>')
