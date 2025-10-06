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

def test_github_issue_visible_lambda_steps():
    with allure.step('Open GitHub'):
        browser.open('https://github.com')

    with allure.step('Search repo'):
        browser.element('.search-input').click()
        browser.element('#query-builder-test').type('eroshenkoam/xcresults').press_enter()

    with allure.step('Open repository'):
        browser.element(by.link_text('eroshenkoam/xcresults')).click()

    with allure.step('Open Issues'):
        browser.element('#issues-tab').click()

    with allure.step('Check issue is visible'):
        browser.element(by.text('fd')).should(be.visible)
