"""Methods for verifying web elements in the Header of the site"""
import allure
import requests
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait as Wait
from pages.base_page import BasePage
from locators.header_page_locators import (HeaderUnauthorizedLocators, HeaderAuthorizedLocators,
                                           StartPagesLocators)

class HeaderPage(BasePage):
    locators = HeaderUnauthorizedLocators
    locators1 = HeaderAuthorizedLocators
    locators2 = StartPagesLocators

    # Checking the structure and display of elements in the Header
    @allure.step("Check the Header is present in the DOM tree on the page")
    def check_header_presence(self):
        return self.element_is_present(self.locators.HEADER_CONTENT)

    @allure.step("Check if the Header is visible on the page")
    def check_header_visibility(self):
        return self.element_is_visible(self.locators.HEADER_CONTENT)

    @allure.step("Get structure of the 1st level of nesting in the Header")
    def get_structure_of_1st_level(self):
        # tags = [element.tag_name for element in elements]
        return self.elements_are_present(self.locators.HEADER_FIRST_LEVEL_ELEMENTS)

    @allure.step("Check if elements of the 1st level of nesting are visible")
    def check_elements_visibility_on_1st_level_in_header(self):
        return all(element.is_displayed() for element in self.get_structure_of_1st_level())

    @allure.step("Get structure of the 2nd level of nesting the Header")
    def get_structure_of_2nd_level(self):
        return self.elements_are_present(self.locators.HEADER_SECOND_LEVEL_ELEMENTS)

    @allure.step("Check if elements of the 2nd level of nesting are visible")
    def check_elements_visibility_on_2nd_level_in_header(self):
        return all(element.is_displayed() for element in self.get_structure_of_2nd_level())

    @allure.step("Get structure of the 3rd level of nesting the Header")
    def get_structure_of_3rd_level(self):
        return Wait(self.driver, 10).until(
            EC.visibility_of_all_elements_located(self.locators.HEADER_THIRD_LEVEL_ELEMENTS))

    @allure.step("Check if elements on the 3rd level of nesting are visible")
    def check_elements_visibility_on_3rd_level_in_header(self):
        return all(element.is_displayed() for element in self.get_structure_of_3rd_level())

    @allure.step("Get structure of the 4th level of nesting the Header")
    def get_structure_of_4th_level(self):
        return self.elements_are_present(self.locators.HEADER_FOURTH_LEVEL_ELEMENTS)

    @allure.step("Check if elements on the 4th level of nesting are visible")
    def check_elements_visibility_on_4th_level_in_header(self):
        return all(element.is_displayed() for element in self.get_structure_of_4th_level())

    @allure.step("Get structure of the 5th level of nesting the Header")
    def get_structure_of_5th_level(self):
        return self.elements_are_present(self.locators.HEADER_FIFTH_LEVEL_ELEMENTS)

    @allure.step("Check if elements on the 5th level of nesting are visible")
    def check_elements_visibility_on_5th_level_in_header(self):
        return all(element.is_displayed() for element in self.get_structure_of_5th_level()[1:4])

    @allure.step("Get structure of the 6th level of nesting the Header")
    def get_structure_of_6th_level(self):
        return self.elements_are_present(self.locators.HEADER_SIXTH_LEVEL_ELEMENTS)

    @allure.step("Check if elements on the 6th level of nesting are invisible")
    def check_elements_invisibility_on_6th_level_in_header(self):
        return all(self.element_is_not_visible(element) for element in self.get_structure_of_6th_level()[:6])


    # Lists of links for an UNAUTHORIZED user

    @allure.step("Get the list of links on different levels of nesting in the Header for an UNAUTHORIZED user - ACTUAL")
    def get_list_of_links_unauth(self):
        return self.elements_are_present(self.locators.HEADER_LINKS_UNAUTH)

    @allure.step("""Get the list of the About, Telegram, Registration, Logo links (direct links) in the Header 
                 for an UNAUTHORIZED user  --  ACTUAL""")
    def get_direct_links_unauth_list(self):
        links = self.get_list_of_links_unauth()
        direct_links = []
        for i in [1, 2, 9, 0]:
            direct_links.append(links[i])
        att1 = [element.get_attribute("href") for element in direct_links]
        # print(*att1, len(att1), sep='\n')
        return direct_links

    @allure.step("""Get the list of the About, Registration, Logo links (direct internal links) in the Header 
                for an UNAUTHORIZED user  --  ACTUAL""")
    def get_direct_internal_links_unauth_list(self):
        direct_links = self.get_direct_links_unauth_list()
        direct_internal_links = []
        for i in [0, 2, 3]:
            direct_internal_links.append(direct_links[i])
        att2 = [element.get_attribute("href") for element in direct_internal_links]
        # print(*att2, len(att2), sep='\n')
        return direct_internal_links

    @allure.step("""Get the list with the Telegram link (direct external links) in the Header 
                for an UNAUTHORIZED user  --  ACTUAL""")
    def get_direct_external_links_unauth_list(self):
        direct_links = self.get_direct_links_unauth_list()
        direct_external_links = []
        for i in [1]:
            direct_external_links.append(direct_links[i])
        att3 = [element.get_attribute("href") for element in direct_external_links]
        # print(*att3, len(att3), sep='\n')
        return direct_external_links

    @allure.step("""Get the list of links in the More dropdown in the Header for an UNAUTHORIZED user  --  ACTUAL""")
    def get_dropdown_links_unauth_list(self):
        dropdown_unauth_links = self.elements_are_present(self.locators.DROPDOWN_LINKS_UNAUTH)
        att4 = [element.get_attribute("href") for element in dropdown_unauth_links]
        # print(*att4, len(att4), sep='\n')
        return dropdown_unauth_links

    @allure.step("""Get the list of the Contacts, Specialists, Contributors, Used Resources links 
                (internal links) in the More dropdown in the Header for an UNAUTHORIZED user  --  ACTUAL""")
    def get_dropdown_internal_links_unauth_list(self):
        links = self.get_dropdown_links_unauth_list()[2:]
        att5 = [element.get_attribute("href") for element in links]
        # print(*att5, len(att5), sep='\n')
        return links

    @allure.step("""Get the list of the Donate, GitHub links 
                (external links) in the More dropdown in the Header for an UNAUTHORIZED user  --  ACTUAL""")
    def get_dropdown_external_links_unauth_list(self):
        links = self.get_dropdown_links_unauth_list()[:2]
        att5 = [element.get_attribute("href") for element in links]
        # print(*att5, len(att5), sep='\n')
        return links




# Link properties for an UNAUTHORIZED user

    @allure.step("Check if links are clickable in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def check_links_clickability_unauth(self):
        return all(link.is_enabled() for link in self.get_list_of_links_unauth()[:9])

    @allure.step("Get attribute 'href' of links in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_links_href_unauth(self):
        return [element.get_attribute("href") for element in self.get_list_of_links_unauth()]

    @allure.step("Get status codes of links in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_links_status_codes_unauth(self):
        status_codes = [requests.head(link_href).status_code for link_href in self.get_links_href_unauth()]
        # print(status_codes, len(status_codes), sep='\n')
        return status_codes

    @allure.step("Check the About, Telegram, Registration, Logo links are visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_direct_links_unauth_visibility(self):
        return all(link.is_displayed() for link in self.get_direct_links_unauth_list())

    @allure.step("""Check the Donate, GitHub, Contacts, Specialists, Contributors, Used Resources links 
                    in the More dropdown are invisible for an UNAUTHORIZED user  --  ACTUAL""")
    def check_dropdown_links_unauth_invisibility(self):
        return all(self.element_is_not_visible(element) for element in self.get_dropdown_links_unauth_list())

    @allure.step("""Check the Donate, GitHub, Contacts, Specialists, Contributors, Used Resources links 
                    in the More dropdown are visible for an UNAUTHORIZED user  --  ACTUAL""")
    def check_dropdown_links_unauth_visibility(self):
        self.click_more_button()
        return all(link.is_displayed() for link in self.get_dropdown_links_unauth_list())

    @allure.step("Check the About link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_about_link_unauth(self):
        return self.element_is_present(self.locators.LINK_ABOUT_UNAUTH)

    @allure.step("Check the About link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_about_link_unauth_visibility(self):
        return self.element_is_visible(self.locators.LINK_ABOUT_UNAUTH)

    @allure.step("Check the Registration link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_registration_link_unauth(self):
        return self.element_is_present(self.locators.LINK_REGISTRATION_UNAUTH)

    @allure.step("Check the Registration link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_registration_link_unauth_visibility(self):
        return self.element_is_visible(self.locators.LINK_REGISTRATION_UNAUTH)

    @allure.step("Check the Logo link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_logo_link_unauth(self):
        return self.element_is_present(self.locators.LOGO_LINK_UNAUTH)

    @allure.step("Check the Logo link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_logo_link_unauth_visibility(self):
        return self.element_is_visible(self.locators.LOGO_LINK_UNAUTH)

    @allure.step("Check the Contacts link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_contacts_link_unauth(self):
        return self.element_is_present(self.locators.LINK_CONTACTS_UNAUTH)

    @allure.step("Check the Contacts link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_contacts_link_unauth_visibility(self):
        self.click_more_button()
        return self.element_is_visible(self.locators.LINK_CONTACTS_UNAUTH)

    @allure.step("Check the Specialists link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_specialists_link_unauth(self):
        return self.element_is_present(self.locators.LINK_SPECIALISTS_UNAUTH)

    @allure.step("Check the Specialists link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_specialists_link_unauth_visibility(self):
        self.click_more_button()
        return self.element_is_visible(self.locators.LINK_SPECIALISTS_UNAUTH)

    @allure.step("Check the Contributors link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_contributors_link_unauth(self):
        return self.element_is_present(self.locators.LINK_CONTRIBUTORS_UNAUTH)

    @allure.step("Check the Contributors link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_contributors_link_unauth_visibility(self):
        self.click_more_button()
        return self.element_is_visible(self.locators.LINK_CONTRIBUTORS_UNAUTH)

    @allure.step("Check the Used Resources link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_used_resources_link_unauth(self):
        return self.element_is_present(self.locators.LINK_USED_RESOURCES_UNAUTH)

    @allure.step("Check the Used Resources link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_used_resources_link_unauth_visibility(self):
        self.click_more_button()
        return self.element_is_visible(self.locators.LINK_USED_RESOURCES_UNAUTH)

    @allure.step("Check the Donate link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_donate_link_unauth(self):
        return self.element_is_present(self.locators.LINK_DONATE_UNAUTH)

    @allure.step("Check the Donate link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_donate_link_unauth_visibility(self):
        self.click_more_button()
        return self.element_is_visible(self.locators.LINK_DONATE_UNAUTH)

    @allure.step("Check the GitHub link is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_github_link_unauth(self):
        return self.element_is_present(self.locators.LINK_GITHUB_UNAUTH)

    @allure.step("Check the GitHub link is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_github_link_unauth_visibility(self):
        self.click_more_button()
        return self.element_is_visible(self.locators.LINK_GITHUB_UNAUTH)




# Links navigation for an UNAUTHORIZED user

    @allure.step("""Click on the About, Registration, Logo (direct internal) links in the Header 
                and thereby open corresponding web pages in the same tab for an UNAUTHORIZED user  --  ACTUAL""")
    def click_on_direct_internal_links_in_header_unauth(self):
        opened_pages = []
        for link in self.get_direct_internal_links_unauth_list():
            link.click()
            opened_pages.append(self.get_current_tab_url())
        # print(*opened_pages, sep='\n')
        return opened_pages

    @allure.step("""Click on the Telegram (direct external) link in the Header
                and thereby open corresponding web pages in the new tab for an UNAUTHORIZED user  --  ACTUAL""")
    def click_on_direct_external_links_in_header_unauth(self):
        opened_pages = []
        self.element_is_present_and_clickable(self.locators.LINK_TELEGRAM_UNAUTH).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        opened_pages.append(current_tab_url)
        self.driver.switch_to.window(self.driver.window_handles[0])
        # print(*opened_pages, sep='\n')
        return opened_pages

    @allure.step("""Click on internal links in the Header and thereby open corresponding web pages in the same tab 
                for an UNAUTHORIZED user user   --   ACTUAL""")
    def click_on_dropdown_internal_links_in_header_unauth(self):
        opened_pages = []
        for link in self.get_dropdown_internal_links_unauth_list():
            self.click_more_button()
            current_url = self.get_current_tab_url()
            link.click()
            Wait(self.driver, 10).until(EC.url_changes(current_url))
            opened_pages.append(self.get_current_tab_url())
        # print(*opened_pages, len(opened_pages), sep='\n')
        return opened_pages

    @allure.step("Click on the About link for an UNAUTHORIZED user   --   ACTUAL")
    def click_on_about_link_unauth(self):
        self.element_is_present_and_clickable(self.locators.LINK_ABOUT_UNAUTH).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Registration link for an UNAUTHORIZED user   --   ACTUAL")
    def click_on_registration_link_unauth(self):
        self.element_is_present_and_clickable(self.locators.LINK_REGISTRATION_UNAUTH).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Logo link for an UNAUTHORIZED user  --  ACTUAL")
    def click_on_logo_link_unauth(self):

        # Wait until the logo becomes clickable and click it
        Wait(self.driver, 10).until(EC.element_to_be_clickable(self.locators.LOGO_LINK_UNAUTH)).click()

        # Wait for the page to reload (document readiness)
        Wait(self.driver, 10).until(EC.presence_of_element_located(self.locators.LOGO_LINK_UNAUTH))

        # Wait until the logo becomes visible
        Wait(self.driver, 10).until(EC.visibility_of_element_located(self.locators.LOGO_LINK_UNAUTH))
        return self.driver.current_url

    @allure.step("Click on the Contacts link for an UNAUTHORIZED user   --   ACTUAL")
    def click_on_contacts_link_unauth(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators.LINK_CONTACTS_UNAUTH).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Specialists link for an UNAUTHORIZED user   --   ACTUAL")
    def click_on_specialists_link_unauth(self):
        self.click_more_button()
        current_url = self.get_current_tab_url()
        self.element_is_present_and_clickable(self.locators.LINK_SPECIALISTS_UNAUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Contributors link for an UNAUTHORIZED user   --   ACTUAL")
    def click_on_contributors_link_unauth(self):
        self.click_more_button()
        current_url = self.get_current_tab_url()
        self.element_is_present_and_clickable(self.locators.LINK_CONTRIBUTORS_UNAUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Used Resources link for an UNAUTHORIZED user   --   ACTUAL")
    def click_on_used_resources_link_unauth(self):
        self.click_more_button()
        current_url = self.get_current_tab_url()
        self.element_is_present_and_clickable(self.locators.LINK_USED_RESOURCES_UNAUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("""Click on external links in the Header 
       and thereby open corresponding web pages on new tabs for unauthorized user  --  for review""")
    def click_on_unauth_external_links_in_header(self):
        opened_pages = []
        # Click on the 'Donate' link
        opened_pages.append(self.click_on_Donate_link_unauth())
        # Click on the 'GitHub' link
        opened_pages.append(self.click_on_GitHub_link_unauth())
        print(opened_pages)
        return opened_pages

    @allure.step("Click on the 'Donate' link for UNAUTHORIZED user --  ACTUAL")
    def click_on_Donate_link_unauth(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators.LINK_DONATE_UNAUTH).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        # print(current_tab_url)
        self.driver.switch_to.window(self.driver.window_handles[0])
        Wait(self.driver, 10).until(EC.url_changes(current_tab_url))
        # print(current_tab_url)
        return current_tab_url

    @allure.step("Click on the 'GitHub' link for UNAUTHORIZED user --  ACTUAL")
    def click_on_GitHub_link_unauth(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators.LINK_GITHUB_UNAUTH).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        # print(current_tab_url)
        return current_tab_url



# Lists and properties of buttons for an UNAUTHORIZED user

    @allure.step("Get the list of buttons in the Header for UNAUTHORIZED user --  ACTUAL")
    def get_buttons_unauth_list(self):
        return self.elements_are_present(self.locators.HEADER_BUTTONS_UNAUTH)

    @allure.step("Check buttons are visible for UNAUTHORIZED user --  ACTUAL")
    def check_buttons_unauth_visibility(self):
        return all(button.is_displayed() for button in self.get_buttons_unauth_list())

    @allure.step("Get the list of 'RU' and 'EN' buttons in the Header for UNAUTHORIZED user --  ACTUAL")
    def get_ru_en_buttons_unauth_list(self):
        return self.elements_are_present(self.locators.RU_EN_BUTTONS_UNAUTH)

    @allure.step("Check if 'RU' and 'EN' buttons are visible for UNAUTHORIZED user --  ACTUAL")
    def check_ru_en_buttons_unauth_visibility(self):
        return all(element.is_displayed() for element in self.get_ru_en_buttons_unauth_list())

    @allure.step("Check the More button is present in the Header for an UNAUTHORIZED user  --  ACTUAL")
    def get_more_button_unauth(self):
        return self.element_is_present(self.locators.MORE_BUTTON_UNAUTH)

    @allure.step("Check the More button is visible for an UNAUTHORIZED user  --  ACTUAL")
    def check_more_button_unauth_visibility(self):
        return self.element_is_visible(self.locators.MORE_BUTTON_UNAUTH)


# Buttons clickability for an UNAUTHORIZED user

    @allure.step("Check if the 'RU' button in the Header is clickable for UNAUTHORIZED user --  ACTUAL")
    def is_ru_button_clickable(self) -> bool:
        return bool(self.element_is_clickable(self.locators.RU_BUTTON_UNAUTH))

    @allure.step("""Check for language change to RU on the page after clicking the 'RU' button 
    for UNAUTHORIZED user --  ACTUAL""")
    def check_language_change_ru_unauth(self):
        self.click_on_ru_button()
        return self.element_is_present(self.locators2.START_UNAUTHORIZED_PAGE_TITLE).text

    @allure.step("Check if the 'EN' button in the Header is clickable for UNAUTHORIZED user --  ACTUAL")
    def is_en_button_clickable(self) -> bool:
        return bool(self.element_is_clickable(self.locators.EN_BUTTON_UNAUTH))

    @allure.step("""Check for language change to EN on the page after clicking the button 'EN' 
    for UNAUTHORIZED user --  ACTUAL""")
    def check_language_change_en_unauth(self):
        self.click_on_en_button()
        return self.element_is_present(self.locators2.START_UNAUTHORIZED_PAGE_TITLE).text




# Text on buttons for an UNAUTHORIZED user

    @allure.step("Get text in buttons in the Header for an unauthorized user")
    def get_text_in_buttons_unauth(self):
        return [button.text for button in self.get_buttons_unauth_list()]




# Lists of links for an AUTHORIZED user

    @allure.step("Get the list of links on different levels of nesting in the Header for an AUTHORIZED user -- ACTUAL")
    def get_links_auth_list(self):
        return self.elements_are_present(self.locators1.HEADER_LINKS_AUTH)

    @allure.step("""Get the list of the Groups, Statistics (x2), About, Telegram, Profile, Logo links 
                (direct links) in the Header for an AUTHORIZED user  --  ACTUAL""")
    def get_direct_links_auth_list(self):
        links = self.get_links_auth_list()
        direct_links = []
        for i in [1, 2, 3, 4, 16, 17, 0]:
            direct_links.append(links[i])
        att1 = [element.get_attribute("href") for element in direct_links]
        # print(*att1, len(att1), sep='\n')
        return direct_links

    @allure.step("""Get the list of the Groups, Statistics (x2), About, Profile, Logo links 
                (direct internal links) in the Header for an AUTHORIZED user  --  ACTUAL""")
    def get_direct_internal_links_auth_list(self):
        direct_links = self.get_direct_links_auth_list()
        direct_internal_links = []
        for i in [0, 1, 2, 4, 5, 6]:
            direct_internal_links.append(direct_links[i])
        att2 = [element.get_attribute("href") for element in direct_internal_links]
        # print(*att2, len(att2), sep='\n')
        return direct_internal_links

    @allure.step("""Get the list with the Telegram link #1 
                (direct external links) in the Header for an AUTHORIZED user  --  ACTUAL""")
    def get_direct_external_links_auth_list(self):
        direct_links = self.get_direct_links_auth_list()
        direct_external_links = []
        for i in [3]:
            direct_external_links.append(direct_links[i])
        att3 = [element.get_attribute("href") for element in direct_external_links]
        # print(*att3, len(att3), sep='\n')
        return direct_external_links

    @allure.step("""Get the list of links in the Header's More dropdown for an AUTHORIZED user  --  ACTUAL""")
    def get_dropdown_links_auth_list(self):
        dropdown_auth_links = self.elements_are_present(self.locators1.DROPDOWN_LINKS_AUTH)
        att1 = [element.get_attribute("href") for element in dropdown_auth_links]
        # print(*att1, len(att1), sep='\n')
        return dropdown_auth_links

    @allure.step("""Get the list of the Groups, Statistics, About, Contacts, Specialists, Contributors, Used Resources,
                Audiometry links (internal links) in the Header's More dropdown for an AUTHORIZED user  --  ACTUAL""")
    def get_dropdown_internal_links_auth_list(self):
        links1 = self.get_dropdown_links_auth_list()[:3]
        links2 = self.get_dropdown_links_auth_list()[6:]
        links = links1 + links2
        att = [element.get_attribute("href") for element in links]
        # print(*att, len(att), sep='\n')
        return links

    @allure.step("""Get the list of the Telegram, Donate, GitHub links (external links) 
                in the Header's More dropdown for an AUTHORIZED user  -- ACTUAL""")
    def get_dropdown_external_links_auth_list(self):
        links = self.get_dropdown_links_auth_list()[3:6]
        att = [element.get_attribute("href") for element in links]
        # print(*att, len(att), sep='\n')
        return links

# Link properties for an AUTHORIZED user

    @allure.step("""Check the Groups, Statistics, About, Telegram, Registration, Logo links are visible
                for an AUTHORIZED user  --  ACTUAL""")
    def check_direct_links_visibility_auth(self):
        return all(link.is_displayed() for link in self.get_direct_links_auth_list())

    @allure.step("""Check the Groups, Statistics, About, Telegram, Donate, GitHub, Contacts, Specialists, Contributors, 
                Used Resources, Audiometry links in the Header's More dropdown are invisible 
                for an AUTHORIZED user  --  ACTUAL""")
    def check_dropdown_links_invisibility_auth(self):
        return all(self.element_is_not_visible(element) for element in self.get_dropdown_links_auth_list())

    @allure.step("""Check the Groups, Statistics, About, Telegram, Donate, GitHub, Contacts, Specialists, Contributors, 
                Used Resources, Audiometry links in the Header's More dropdown are visible for an AUTHORIZED user
                --  ACTUAL""")
    def check_dropdown_links_visibility_auth(self):
        self.click_more_button()
        return all(link.is_displayed() for link in self.get_dropdown_links_auth_list())

    @allure.step("Check the Logo link is present in the Header for an AUTHORIZED user  --  ACTUAL")
    def check_logo_link_auth(self):
        return self.element_is_present(self.locators1.LOGO_LINK_AUTH)

    @allure.step("Check the Logo link is visible for an AUTHORIZED user  --  ACTUAL")
    def check_logo_link_auth_visibility(self):
        return self.element_is_visible(self.locators1.LOGO_LINK_AUTH)


# Next step of refactoring
    @allure.step("Check the 'Profile' link is present in the Header for an authorized user -- FOR REVIEW")
    def check_profile_link_presence(self):
        return self.element_is_present(self.locators1.LINK_PROFILE_AUTH)

    @allure.step("Check the 'Profile' link is visible for an authorized user -- FOR REVIEW")
    def check_profile_link_visibility(self):
        return self.element_is_visible(self.locators1.LINK_PROFILE_AUTH)





# Buttons for an AUTHORIZED user

    @allure.step("Get the list of buttons in the Header for an authorized user")
    def get_buttons_auth_list(self):
        all_buttons = self.elements_are_present(self.locators1.HEADER_BUTTONS_AUTH)
        header_buttons = all_buttons[:3]
        header_buttons.append(all_buttons[-1])
        att = [element.get_attribute("type") for element in header_buttons]
        # print(*att, len(att), sep='\n')
        return header_buttons
        # return self.elements_are_present(self.locators.HEADER_BUTTONS)[:4]


    @allure.step("Check buttons are visible are visible for an authorized user")
    def check_buttons_auth_visibility(self):
        return all(button.is_displayed() for button in self.get_buttons_auth_list())

    @allure.step("Get the list of 'ru' and 'en' buttons in the Header for unauthorized and authorized users")
    def get_list_of_ru_en_buttons(self):
        return self.elements_are_present(self.locators.RU_EN_BUTTONS)

    @allure.step("Check if 'ru' and 'en' buttons are visible for unauthorized and authorized users")
    def check_ru_en_buttons_visibility(self):
        return all(element.is_displayed() for element in self.get_list_of_ru_en_buttons())

    @allure.step("Check the 'More' button is present in the Header for unauthorized and authorized users")
    def check_more_button_presence(self):
        return self.element_is_present(self.locators.MORE_BUTTON)

    @allure.step("Check the 'More' button is visible for unauthorized and authorized users")
    def check_more_button_visibility(self):
        return self.element_is_visible(self.locators.MORE_BUTTON)

    @allure.step("Check the 'Logout' button is present in the Header for an authorized user")
    def check_logout_button_presence(self):
        return self.element_is_present(self.locators1.LOGOUT_BUTTON)

    @allure.step("Check the 'Logout' button is visible for an authorized user")
    def check_logout_button_visibility(self):
        return self.element_is_visible(self.locators1.LOGOUT_BUTTON)


# Text for an AUTHORIZED user

    @allure.step("Check the user name is present in the Header for an authorized user")
    def check_user_name_presence(self):
        return self.element_is_present(self.locators1.USER_NAME)

    @allure.step("Check the user name is visible for an authorized user")
    def check_user_name_visibility(self):
        return self.element_is_visible(self.locators1.USER_NAME)

    # Checks of text in the Header
    @allure.step("Get text in the 'About', 'Telegram', 'Registration' links in the Header for an unauthorized user")
    def get_text_in_direct_links_unauth(self):
        return [link.text for link in self.get_direct_links_unauth_list()[:3]]

    @allure.step("""Get text in the 'Groups', 'Statistics', 'About', 'Telegram' links in the Header 
    for an authorized user""")
    def get_text_in_direct_links_auth(self):
        direct_links_text = [link.text for link in self.get_direct_links_auth_list()[:4]]
        # print(*direct_links_text, len(direct_links_text), sep='\n')
        return direct_links_text

    @allure.step("""Get text in the 'Donate', 'GitHub', 'Contacts', 'Specialists', 'Contributors', 'Used Resources'  
    links in the Header""")
    def get_text_of_links_in_more(self):
        self.click_more_button()
        more_links_text = [link.text for link in self.get_dropdown_links_unauth_list()]
        # print(*more_links_text, len(more_links_text), sep='\n')
        return more_links_text
        # return [link.text for link in self.get_list_of_links_in_more()]



    @allure.step("Get text in buttons in the Header for an authorized user")
    def get_text_in_buttons_auth(self):
        return [button.text for button in self.get_buttons_auth_list()[:3]]

    @allure.step("Get text in 'ru' and 'en' buttons in the Header")
    def get_text_in_ru_en_buttons(self):
        return [button.text for button in self.get_list_of_ru_en_buttons()]


    # Checks of links in the Header

    @allure.step("Check if links are clickable in the Header for an authorized user")
    def check_links_clickability_auth(self):
        return all(link.is_enabled() for link in self.get_links_auth_list())

    @allure.step("Get attribute 'title' of the 'Telegram' link in the Header")
    def get_tg_link_title(self):
        return self.get_link_title(self.locators.LINK_TELEGRAM)

    @allure.step("Get attribute 'href' of links in the Header for an authorized user")
    def get_links_href_auth(self):
        att = [element.get_attribute("href") for element in self.get_links_auth_list()]
        # print(*att, len(att), sep='\n')
        return att
        # return [element.get_attribute("href") for element in self.get_list_of_links_auth()]

    @allure.step("Get status codes of links in the Header for an authorized user")
    def get_links_status_codes_auth(self):
        status_codes = [requests.head(link_href).status_code for link_href in self.get_links_href_auth()]
        # print(status_codes, len(status_codes), sep='\n')
        return status_codes




# Checks of links navigation for an AUTHORIZED user

    @allure.step("""Click on direct internal links in the Header and thereby open corresponding web pages 
                for an AUTHORIZED user  --  ACTUAL""")
    def click_on_direct_internal_links_in_header_auth(self):
        opened_pages = []
        current_url = self.get_current_tab_url()

        # Click on the 'Statistics' link #1
        self.element_is_present_and_clickable(self.locators1.LINK_STATISTICS_AUTH1).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        opened_pages.append(current_url)

        # Click on the 'Groups' link #1
        self.element_is_present_and_clickable(self.locators1.LINK_GROUPS_AUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        opened_pages.append(current_url)

        # Click on the 'About' link #1
        self.element_is_present_and_clickable(self.locators1.LINK_ABOUT_AUTH1).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        opened_pages.append(current_url)

        # Click on the 'Statistics' link #3
        self.element_is_present_and_clickable(self.locators1.LINK_STATISTICS_AUTH3).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        opened_pages.append(current_url)

        # Click on the 'Profile' link
        self.element_is_present_and_clickable(self.locators1.LINK_PROFILE_AUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        opened_pages.append(current_url)
        # print(*opened_pages, sep='\n')
        return opened_pages

    @allure.step("""Click on direct external links in the Header (the Telegram link #1)
                and thereby open corresponding web pages in the new tab for an AUTHORIZED user  --  ACTUAL""")
    def click_on_direct_external_links_in_header_auth(self):
        opened_pages = []

        self.element_is_present_and_clickable(self.locators1.LINK_TELEGRAM_AUTH1).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        opened_pages.append(current_tab_url)
        self.driver.switch_to.window(self.driver.window_handles[0])
        # print(*opened_pages, sep='\n')
        return opened_pages

    @allure.step("Click on the 'Groups' link #2 for AUTHORIZED user")
    def click_on_Groups_link_auth2(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_GROUPS_AUTH2).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the 'Statistics' link #2 for AUTHORIZED user")
    def click_on_Statistics_link_auth2(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_STATISTICS_AUTH2).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the 'About' link #2 for AUTHORIZED user")
    def click_on_About_link_auth2(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_ABOUT_AUTH2).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Contacts link for an AUTHORIZED user  --  ACTUAL")
    def click_on_Contacts_link_auth(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_CONTACTS_AUTH).click()
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Specialists link for an AUTHORIZED user  --  ACTUAL")
    def click_on_Specialists_link_auth(self):
        current_url = self.get_current_tab_url()
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_SPECIALISTS_AUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Contributors link for an AUTHORIZED user  --  ACTUAL")
    def click_on_Contributors_link_auth(self):
        current_url = self.get_current_tab_url()
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_CONTRIBUTORS_AUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Used Resources link for an AUTHORIZED user  --  ACTUAL")
    def click_on_Used_Resources_link_auth(self):
        current_url = self.get_current_tab_url()
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_USED_RESOURCES_AUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("Click on the Audiometry link for an AUTHORIZED user  --  ACTUAL")
    def click_on_Audiometry_link_auth(self):
        current_url = self.get_current_tab_url()
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_AUDIOMETRY_AUTH).click()
        Wait(self.driver, 10).until(EC.url_changes(current_url))
        current_url = self.get_current_tab_url()
        # print(current_url)
        return current_url

    @allure.step("""Click on external links in the Header and thereby open corresponding web pages on new tabs
                for an  AUTHORIZED user  --  unusable till changing UI""")
    def click_on_auth_external_links_in_header(self):
        opened_pages = []
        # Click on the 'Telegram' link
        self.element_is_present_and_clickable(self.locators.LINK_TELEGRAM).click()

        # Click on the 'GitHub', 'Donate' links
        self.click_more_button()

        new_tabs = [link.click() for link in self.get_dropdown_external_links_auth_list()]
        # print(len(new_tabs))
        # Get the list of opened tabs urls
        # for i in range(1, len(new_tabs) + 2):
        for i in range(len(new_tabs)):
            self.driver.switch_to.window(self.driver.window_handles[i])
            opened_pages.append(self.get_current_tab_url())
        # print(*opened_pages)
        return opened_pages

    @allure.step("Click on the 'Telegram' link #1 for AUTHORIZED user")
    def click_on_Telegram_link_auth1(self):
        self.element_is_present_and_clickable(self.locators1.LINK_TELEGRAM_AUTH1).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        self.driver.switch_to.window(self.driver.window_handles[0])
        return current_tab_url

    @allure.step("Click on the 'Telegram' link #2 for AUTHORIZED user")
    def click_on_Telegram_link_auth2(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_TELEGRAM_AUTH2).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        self.driver.switch_to.window(self.driver.window_handles[0])
        return current_tab_url

    @allure.step("Click on the 'Donate' link for AUTHORIZED user")
    def click_on_Donate_link_auth(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_DONATE_AUTH).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        self.driver.switch_to.window(self.driver.window_handles[0])
        return current_tab_url

    @allure.step("Click on the 'GitHub' link for AUTHORIZED user")
    def click_on_GitHub_link_auth(self):
        self.click_more_button()
        self.element_is_present_and_clickable(self.locators1.LINK_GITHUB_AUTH).click()
        self.driver.switch_to.window(self.driver.window_handles[1])
        current_tab_url = self.get_current_tab_url()
        # print(current_tab_url)
        self.driver.switch_to.window(self.driver.window_handles[0])
        # print(self.get_current_tab_url())
        return current_tab_url

    @allure.step("Click on the 'Logo' link for an AUTHORIZED user  --  ACTUAL")
    def click_on_logo_link_auth(self):

        # Wait until the logo becomes clickable and click it
        Wait(self.driver, 10).until(EC.element_to_be_clickable(self.locators1.LOGO_LINK_AUTH)).click()

        # Wait for the page to reload (document readiness)
        Wait(self.driver, 10).until(EC.presence_of_element_located(self.locators1.LOGO_LINK_AUTH))

        # Wait until the logo becomes visible
        Wait(self.driver, 10).until(EC.visibility_of_element_located(self.locators1.LOGO_LINK_AUTH))
        return self.driver.current_url








# Checks of buttons clicking in the Header for UNAUTHORIZED user

    @allure.step("""Check for dropdown is open/closed after clicking on the Header's More button 
                for an UNAUTHORIZED user  --  ACTUAL""")
    def check_dropdown_opens_and_closes_unauth(self):
        dropdown_state = 0
        if self.check_dropdown_links_unauth_invisibility():
            dropdown_state = 1
        if self.check_dropdown_links_unauth_visibility():
            dropdown_state = 2
        self.click_more_button()
        if self.check_dropdown_links_unauth_invisibility():
            dropdown_state = 3
        if dropdown_state == 3:
            return True



# Checks of buttons clicking in the Header for an AUTHORIZED user

    @allure.step("""Check for dropdown is open/closed after clicking on the Header's More button for an AUTHORIZED user 
                --  ACTUAL""")
    def check_dropdown_opens_and_closes_auth(self):
        dropdown_state = 0
        if self.check_dropdown_links_invisibility_auth():
            dropdown_state = 1
        if self.check_dropdown_links_visibility_auth():
            dropdown_state = 2
        self.click_more_button()
        if self.check_dropdown_links_invisibility_auth():
            dropdown_state = 3
        if dropdown_state == 3:
            return True



    # Checks of buttons clicking in the Header  --  for REVIEW
    @allure.step("Click on the 'More' button for every user")
    def click_more_button(self):
        return self.element_is_present_and_clickable(self.locators.MORE_BUTTON).click()


    @allure.step("Click on the 'ru' button in the Header for every user")
    def click_on_ru_button(self):
        self.element_is_present_and_clickable(self.locators.RU_BUTTON).click()

    @allure.step("Click on the 'en' button in the Header for every user")
    def click_on_en_button(self):
        self.element_is_present_and_clickable(self.locators.EN_BUTTON).click()

    @allure.step("Check for language change to RU on the page after clicking the button 'ru' for an authorized user")
    def check_language_change_ru_auth(self):
        self.click_on_ru_button()
        return self.element_is_present(self.locators2.START_AUTHORIZED_PAGE_TITLE).text

    @allure.step("Check for language change to EN on the page after clicking the button 'en' for an authorized user")
    def check_language_change_en_auth(self):
        self.click_on_en_button()
        return self.element_is_present(self.locators2.START_AUTHORIZED_PAGE_TITLE).text

    @allure.step("Click on the 'Logout' button in the Header for an authorized user")
    def click_logout_button_auth1(self):
        self.check_logout_button_presence().click()

    @allure.step("Click on the Logout button in the Header for an AUTHORIZED user  --  ACTUAL")
    def click_logout_button_auth(self):
        button = self.check_logout_button_presence()
        button.click()
        Wait(self.driver, 10).until(EC.staleness_of(button))

    @allure.step("Check for user logout after clicking on the button 'Logout' in the Header for an authorized user")
    def check_auth_user_logout(self):
        start_element = self.element_is_present(self.locators2.START_AUTHORIZED_PAGE_TITLE).text
        # print(start_element)
        self.click_logout_button_auth()
        # Waiting for the final URL
        Wait(self.driver, 60).until(lambda d: d.current_url.startswith("https://www.brainup.site/"))
        final_element = self.element_is_present(self.locators2.START_UNAUTHORIZED_PAGE_TITLE).text
        # print(final_element)
        return final_element

    # Checking images in the Header
    @allure.step("Check if the 'Logo' image is present in the Header for an unauthorized user")
    def check_unauth_logo_image_presence(self):
        return self.element_is_present(self.locators.LOGO_IMAGE_UNAUTH)

    @allure.step("Check if the 'Logo' image is present in the Header for an authorized user")
    def check_auth_logo_image_presence(self):
        return self.element_is_present(self.locators1.LOGO_IMAGE_AUTH)

    @allure.step("Check if the 'Logo' image is visible in the Header for an unauthorized user")
    def check_unauth_logo_image_visibility(self):
        return self.element_is_visible(self.locators.LOGO_IMAGE_UNAUTH)

    @allure.step("Check if the 'Logo' image is visible in the Header for an authorized user")
    def check_auth_logo_image_visibility(self):
        return self.element_is_visible(self.locators1.LOGO_IMAGE_AUTH)

    @allure.step("Get attribute 'xmlns' of the 'Logo' image in the Header for an unauthorized user")
    def get_xmlns_of_unauth_logo_image(self):
        return self.element_is_present(self.locators.LOGO_IMAGE_UNAUTH).get_attribute("xmlns")

    @allure.step("Get attribute 'xmlns' of the 'Logo' image in the Header for an authorized user")
    def get_xmlns_of_auth_logo_image(self):
        return self.element_is_present(self.locators1.LOGO_IMAGE_AUTH).get_attribute("xmlns")

    @allure.step("Get size of the 'Logo' image in the Header for an unauthorized user")
    def get_size_of_unauth_logo_image(self):
        return self.get_image_size(self.locators.LOGO_IMAGE_UNAUTH)

    @allure.step("Get size of the 'Logo' image in the Header for an authorized user")
    def get_size_of_auth_logo_image(self):
        return self.get_image_size(self.locators1.LOGO_IMAGE_AUTH)

    @allure.step("Check if size of the 'Logo' image changes after resizing in the Header for an unauthorized user")
    def check_size_changes_of_unauth_logo_image(self):
        image_size_before = self.get_size_of_unauth_logo_image()
        self.driver.set_window_size(220, 1100)
        image_size_after = self.get_size_of_unauth_logo_image()
        changes = 1 if image_size_before == image_size_after else 0
        # print("\nAn image size is not changed after resizing" if changes == 1 else "\nThe 'Logo' image size is changed")
        return changes

    @allure.step("Check if size of the 'Logo' image doesn't change after resizing in the Header for an authorized user")
    def check_size_changes_of_auth_logo_image(self):
        image_size_before = self.get_size_of_auth_logo_image()
        self.driver.set_window_size(800, 1100)
        window_size = self.driver.get_window_size()
        # Wait(self.driver, 10).until(lambda d: self.get_size_of_auth_logo_image()['width'] > 0)
        window_resolution = f"{window_size['width']}x{window_size['height']}"
        image_size_after = self.get_size_of_auth_logo_image()
        changes = 0 if image_size_before == image_size_after else 1
        print(f"\nAfter resizing the screen till {window_resolution} px")
        print(f"the 'Logo' image size {image_size_before} is not changed" if changes == 0
              else f"the 'Logo' image size is changed from {image_size_before} to {image_size_before}")
        if image_size_before == image_size_after:
            return f"Image size unchanged after resizing to {window_resolution}"
        else:
            return f"Image size changed after resizing to {window_resolution}"
        # return changes

    @allure.step("Check if the 'Logo' image is hidden after resizing in the Header for an authorized user")
    def check_invisibility_of_auth_logo_image(self):
        image_size_before = self.get_size_of_auth_logo_image()
        self.driver.set_window_size(750, 1100)
        window_size = self.driver.get_window_size()
        window_resolution = f"{window_size['width']}x{window_size['height']}"
        image_invisibility = self.element_is_not_visible(self.locators1.LOGO_IMAGE_AUTH)
        hiding = 1 if image_invisibility else 0
        print(f"\nAfter resizing the screen till {window_resolution} px")
        print(f"The 'Logo' image is hidden" if hiding == 1 else f"The 'Logo' image isn't hidden")
        if image_invisibility:
            return f"The 'Logo' image is hidden after resizing to {window_resolution}"
        else:
            return f"The 'Logo' image isn't hidden after resizing to {window_resolution}"
        # return image_invisibility


    @allure.step("Check if the profile avatar is present in the Header for an authorized user")
    def check_auth_profile_avatar_presence(self):
        return self.element_is_present(self.locators1.PROFILE_AVATAR)

    @allure.step("Check if the profile avatar is visible in the Header for an authorized user")
    def check_auth_profile_avatar_visibility(self):
        return self.element_is_visible(self.locators1.PROFILE_AVATAR)

    @allure.step("Get attribute 'src' of the profile avatar in the Header for an authorized user")
    def get_src_of_auth_profile_avatar(self):
        return self.element_is_present(self.locators1.PROFILE_AVATAR).get_attribute("src")

    @allure.step("Get attribute 'alt' of the profile avatar in the Header for an authorized user")
    def get_alt_of_auth_profile_avatar(self):
        return self.element_is_present(self.locators1.PROFILE_AVATAR).get_attribute("alt")

    # Checking icons in the Header
    @allure.step("Get the list of the 'Headphone' and 'Logout' icons in the Header for an authorized user")
    def get_list_of_auth_icons(self):
        return self.elements_are_present(self.locators1.HEADER_ICONS)[1:]

    @allure.step("Check all icons are visible in the Header for an authorized user")
    def check_auth_icons_visibility(self):
        self.click_more_button()
        return all(icon.is_displayed() for icon in self.get_list_of_auth_icons())

    @allure.step("Get attribute 'xmlns' of icons in the Header for an authorized user")
    def get_auth_icons_xmlns(self):
        return [icon.get_attribute('xmlns') for icon in self.get_list_of_auth_icons()]
