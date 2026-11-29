"""Chapter 20, exact OU figure diagnostics and four-viewport browser checks."""
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width

ROOT=Path(__file__).resolve().parents[1]

def normal_cdf(x): return .5*math.erfc(-x/math.sqrt(2))
def mass(q,v): return normal_cdf((1-q)/math.sqrt(v))-normal_cdf((-1-q)/math.sqrt(v))
def density(x,q,v): return math.exp(-(x-q)**2/(2*v))/math.sqrt(2*math.pi*v)
def current(x,q,v): return (-x+(x-q)/v)*density(x,q,v)

def moments(q0,v0,t):return q0*math.exp(-t),1+(v0-1)*math.exp(-2*t)

def close(a,b,tol=1e-6):assert math.isclose(a,b,rel_tol=0,abs_tol=tol),(a,b,tol)

html=in_memory_page('20-kolmogorov-equations',20)
with sync_playwright() as p:
    browser=launch(p)
    for width in (1280,768,390,320):
        page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content(html,wait_until='domcontentloaded')
        assert page.locator('section[id]').count()==5
        current_figure=page.locator('#ch20-fig-current')
        dual_figure=page.locator('#ch20-fig-duality')
        assert current_figure.locator('svg polyline').count()==4
        assert dual_figure.locator('svg polyline').count()==4
        t=page.locator('#ch20-current-time');q0=page.locator('#ch20-mean');v0=page.locator('#ch20-variance')
        for m,v,time in [(2,.25,0),(2,.25,.7),(0,1,1),(0,2,4),(-2,.5,2)]:
            q0.fill(str(m));v0.fill(str(v));t.fill(str(time));q,var=moments(m,v,time)
            out=current_figure.locator('[data-reading]')
            close(float(out.get_attribute('data-q')),q)
            close(float(out.get_attribute('data-v')),var)
            close(float(out.get_attribute('data-mass')),mass(q,var),2e-6)
            close(float(out.get_attribute('data-flux')),current(-1,q,var)-current(1,q,var))
            if m==0 and v==1:close(float(out.get_attribute('data-flux')),0)
        q0.fill('2');v0.fill('0.25');t.fill('0.7')
        for tm in (.1,.7,2):
            t.fill(str(tm));central=(mass(*moments(2,.25,tm+1e-4))-mass(*moments(2,.25,tm-1e-4)))/(2e-4)
            close(float(current_figure.locator('[data-reading]').get_attribute('data-flux')),central,2e-6)
        current_figure.locator('[data-action=reset]').click();close(float(t.input_value()),0)
        t.focus();t.press('End');close(float(t.input_value()),4);t.press('Home');close(float(t.input_value()),0)
        dt=page.locator('#ch20-dual-time');freq=page.locator('#ch20-frequency')
        for k,time in [(0,0),(0,4),(1,0),(.5,1),(3,4),(3,0),(2.5,1.5)]:
            freq.fill(str(k));dt.fill(str(time));q,var=moments(1,.5,time)
            exact=math.exp(-k*k*var/2)*math.cos(k*q)
            out=dual_figure.locator('[data-reading]')
            close(float(out.get_attribute('data-exact')),exact)
            close(float(out.get_attribute('data-left')),exact,2e-6)
            close(float(out.get_attribute('data-right')),exact,2e-6)
        dual_figure.locator('[data-action=reset]').click();close(float(dt.input_value()),0)
        freq.focus();freq.press('Home');close(float(freq.input_value()),0)
        assert not errors,errors
        # Check overflow only against the page-level viewport, not scrolling regions.
        assert_page_width(page,width)
        q0.fill('2');v0.fill('0.25');t.fill('0');dt.fill('1');freq.fill('1')
        for figure in ('ch20-fig-current','ch20-fig-duality'):
            destination=ROOT/'audits'/'offline-figures'/f'{figure}-{width}.png'
            destination.parent.mkdir(parents=True,exist_ok=True)
            page.locator('#'+figure).screenshot(path=str(destination))
        page.close()
    browser.close()
print('Chapter 20 exact OU moments, flux, Gaussian duality, keyboard and four-width tests passed')
