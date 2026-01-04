from pages.feature_page import FeaturePage

def test_p14_google_image_search_ai_art(page):
    feature = FeaturePage(page)
    feature.open('https://www.google.com/search?tbm=isch')
    feature.search('ai art images')
    feature.wait_for_results()
    feature.screenshot('result.png')