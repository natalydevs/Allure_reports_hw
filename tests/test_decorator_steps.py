import allure
from selene import by, be
from selene import browser

@allure.tag('web', 'ui', 'smoke')
@allure.severity(allure.severity_level.NORMAL)
@allure.label('owner', 'NKostiuchenko')
@allure.feature('GitHub browsing')
@allure.story('User can find an issue by search')
@allure.link('https://github.com', name='GitHub')
@allure.testcase('NK-010', 'Search repo and check issue visibility')

@allure.step('Open GitHub main page')
def open_github():
    browser.open('https://github.com')

@allure.step('Search repository: {query}')
def search_repo(query: str):
    browser.element('.search-input').click()
    browser.element('#query-builder-test').type(query).press_enter()

@allure.step('Open repository page')
def open_repo():
    browser.element(by.link_text('eroshenkoam/xcresults')).click()

@allure.step('Open Issues tab')
def open_issues():
    browser.element('#issues-tab').click()

@allure.step('Verify issue with title is visible: {title}')
def should_see_issue(title: str):
    browser.element(by.text(title)).should(be.visible)

def test_github_issue_visible_decorator_steps():
    open_github()
    search_repo('eroshenkoam/xcresults')
    open_repo()
    open_issues()
    should_see_issue('Support distribution via Homebrew')
