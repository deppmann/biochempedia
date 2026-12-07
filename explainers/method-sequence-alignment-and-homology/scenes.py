"""Sequence alignment and homology search, timed to the supplied Kokoro audio."""

from base64 import b64decode
from io import BytesIO

from PIL import Image

from bp_parts import *
from bp_style import EndCard

# COLOR MAP (from the earlier film)
# Blue: main sequence or apparatus. Teal: comparison. Grey: scaffold.
# Yellow: shared feature or candidate. Green: experimental confirmation.
# Red: rejected inference or independent gains. Gold: dates and questions.
BOARD = "#273642"
TILE = "#385361"
EDGE = "#506577"
WELL = "#1B2732"
TOP = 1.95
SECOND = 0.25
TRACK_LEFT = -3.25
TRACK_WIDTH = 7.2
IDENTITY_COLUMNS = 50
# Schematic full-length alignment. Each listed position represents one match.
MATCHES = (0, 3, 6, 8, 11, 13, 17, 19, 20, 22, 25, 27, 29, 31, 33, 36, 38, 40, 43, 46, 49)
MATCH_PCT = 100 * len(MATCHES) / IDENTITY_COLUMNS
QUESTION = "Does a sequence match prove phosphorylation in cells?"
QUESTION_STYLE = dict(y=2.42, size=36, max_w=11.35)

# The illustrated brain inset is embedded so the scene file is self-contained.
BRAIN_IMAGE = (
    b"UklGRpYXAABXRUJQVlA4WAoAAAAQAAAAxwAAhAAAQUxQSJIKAAABDAVt2zANf9w9G4KIUNi2bZO9k/YMGRJQGb22UT0j"
    b"HQErgTqOHGpp1GZOpBvoG7T6tP8mfu2ykTyHir2jl26EJNt24zbCt1197SGzmvW1/43lGG8iigBByOOImABftLYZkrZt"
    b"237EEY3TuGzbtm3btm3btm3buO/Ltm3r7IqII2pf6O6qzKzqXo6ICbAtZSbJhiIoVvp34pxzIuhXBMVK/3a1Oo6kGECc"
    b"+g7v0KfzXqUPlIIBelSwOK/o2w0bNWq4R2/xTiAigIg0BaAsqS8zJYkqAMgkS+xy+m3PvfvV999/9cHT1x+68sQApMOr"
    b"c853dHh1zjn1XgWAoHxJI6kBaU6WKeodgI65drvhzT/Z7O/PHruwoFj1rg8pT7ImA1Fx6hW9R6154buZJFMIMSYzsxRj"
    b"SCT56okrTz1qzHTLbHPMRXc8+uQj91xy+LZLTgIAqoKSdV5OtUQVfU6w2L53fUsyh5gsN2sxGMn/fvixh43/+crlG08K"
    b"wLty7EzqIFlUAcj0ax92w2u/kGQKKReeQiLJFEKIvUOIiSR/v2PD4YC6UmwbVREFMNFGV71VY+8UouWSzcxy45ZCJPnZ"
    b"abMBXsqwgdWXaigga976C8l6DDFZblWLkRx3ybSASmlSDc1YRRV0bf4iyRiS5VZPtcw/TpwEUCnMzHSsVlDUAZu9Q6Zo"
    b"uT1aIL/btRNQKc4OUoW6oh7A0o+SMeU2aoF8ffMuQIszM5nUhlMAXSvfTcaU26xF8u2thkBuKRqYWROiAIaueMYHpMXc"
    b"hlMg39kI9kjRiakDBbDoBZ+STDFXG4rknCL56JvdFTuXmbSbE3Su/xzJFFKuPFTJOQV+vzlEyrDNRIFN3yYtpNzuA3mW"
    b"wBW1vwMWeIqMKbdv6CenwLuGwBWk3Ty6To6MKbdN3Ak59V71nHMOfHwoXDGbi2KBF2gxtyZJeOIo13POOfCxIdC2Iw67"
    b"RAbL7cQPHJgIBj40HFqcJDNTQDKTljjIWcwxt2zWcZAf+MJk8EUpx2SLHbrvZLTcYL0wcHcS9g38ajGoFGaZ0hrFmKcY"
    b"clXBNyQtR/ZsDZFCTFI5xQSvsJar472mzHMcXFFKWOsx+Zus5XZPWrbIO7vhijCTVMpjpo8YcovDuqWBT48WV4jZQDWc"
    b"YLkfGXPLeUHIyzU+5FSKOaqEKOTgyJgH+hqvhBYkWUkFFniGlvLAH7g5tCCrKB4jzooMlgeByX6ayLlCSjpgxffp7z7J"
    b"hfk7r4G2iKLzFDI83R1G1x7rK0NbQjH5s0wp7wjNcMLn4VrBY5EvWcuticeBWgTOU14cWhVNeCz3L0Mun5zUPHLICnyq"
    b"OpMeK4+rx1w+i5hZywGYyI/cDb5iigXH1VPuXV/k7s5+lDEbNzO0lMOU3zDmAXNQNNXfnwb3QqIdLzB4SXooHfnBWGh1"
    b"FEewlutCA2SRkAP/PyFcVRxmryUrjIQWK+XA14bDVUUeYswF01XtwPs7VCqhWJkxV5ETCJBHF7nGa+GrIY/V21OjgbtC"
    b"K6BYiilXlYNHGgRWWUoLQyvgnmasTNfrcuL7w1VWeezEmAdyfJqsHHg6fEkO0/1mVjVaIZBvKSwMV4po98uMuXlCMDdL"
    b"KZLKJr7TrVKGxxkMuYWLwU45cH/4EhTrMOTBsaV/ZoErzGGG3y2VxouQI59SLUpUn2PIbZiecuCu8AUpjmDIg+dkP00i"
    b"rhCVeUOyYqAEbVDGI++DFuLwIGMuEdydBdSAVnLkatACFMvklMtlOxyvSpX6y94V4HAfY3klWdBw4nrQphxm6MllvyCx"
    b"/pKXpjx2ZyjrFU1cFBpR3NAuKEAjNZ4EHxG8wNQGKEEnkU/DBQRDPm8LNVsxfj8Sioz9kVYUMEcIioG3mmbFLTLR78WF"
    b"IXLticvgPucwp+WyOHktI9drxmMbhtzGaavG3fGYU1w3EEEHFzUh6PiAqZ21bZFvqqYcpvy3buVQjKvIZjav3WYUC9Ny"
    b"088BW+C51KFQrvEQe8wtydTc+KQ45PQcea/dZhzmyVbUq5v46SfT1JT/1K0NUIZKwBrjf292mxB0vMvUBloGX20/p+Bx"
    b"MWs2uIAD66z+b06xNFMeZOIOvtyM/+fg3AuMzXFt7o67AzMQy+FHQLEKU3OXj8ccQvzmu2kKirsYC6IM/VS0wMfsZgFZ"
    b"lqnFahOAfWo8xh4BwcR/0op5ac3SfHYP+XeZBl2RLzlZVHFtPVQJJ48LCdwFj5DHlozVcnIAbxfOiFj9p/FEIcHYH7NV"
    b"yAcQwltl5A6jcOAJ8BZXHMpQuTi7EWBZyn9NIS5B3LAPGBpj1cWSEXgsFJkOC9XqsVqwDtrItPpfE4orBIo1xrFmDRSs"
    b"4NBX4JVQFOyx+CdkNKuMu7Os81Sfvzgoxhz3C+MA8twp8C44FO+Ayc5mtArtvpOlcTNLGRAPHMFgA8XONe4LRbnO43Ra"
    b"sEFOjTdApSSI4qAe5lqI1rbYLgXe1eUE5TvMfce/JJliyz2TdrdAXtEBQRUVmG6HK/7/PWnRWqtfSyGSX20LEVTTOQAY"
    b"vcadJENMZmYpRmuCctYWSPKrw8fACSrrvAqA5e/4m402ccn2y8uXrz8KUFRc1AHT7Hnvhz//9cfXr9z/wN9mFaIQhSK3"
    b"BAAVtKA6AB0TTDnZCAAbMbalyjWehG4VtKjzDn1qBx5gqM48bQTehrvtLOJEACcz/GOpJYpbH5ZT43Ut1r9iA8bU9kqt"
    b"cW88WoBiT1ocuMzSbLj1AI9tAms2AFmvwDuglq5i8FjyE+ZgA5LZv7OIyxtqQloFj9En/UemEK1NWUG9Y317KMoWgAKz"
    b"XvgdSaaQ2lGJqf6OOKmApENJUWDM6me+8AfJaBWxVIBZP9acFRW4BzyqoSqAUwCYbLmTviBDKsDMmrCQaVaYmVlTVkzk"
    b"x8OcVMFkazUHiHoBMGrf78gYUgMWQ7Q6cwwxWe8UQyLDN2RqpsFeZg0VnCwuDkV7FvXABAd9RjLH0Dsae9f+DOyzXmfv"
    b"L4+dY+Rqf+ZUVJ/lhTo3g6JgRZQnmZQCQBQYvu41H2X2+8OjJ222yPSTzrjy4be99du4WPvny0dPXnEEAKycgrWOBf61"
    b"ATwqmidJpmMGIAqga54N9zr6pGP33XCBsWhQJpp+1pmnGAYA6qQTB7JWRslW50OzQlF5SXPjg1IAUUWjznt14tR79O28"
    b"CgDpwD3sacaqkvLfGwCKamukBBsoBYA49b3VCRoV55wT9OvcyGdYs4bMrBoxcy2oQytKUoLJdMwp6jD0JuZgjeRKph7+"
    b"tz460KqydEn7wAF7/kmG1E8FLYVEfrgEPNrvXhCH6S/6nYxWkVAn+d5+I+DRjmxDTQAKTHXYx2SsgkX2PH/ysp2Aw6BS"
    b"fcB5YOQeXzJYaSnx8lkAQAWDSA17AeKBCW9lsAYsJmsukHsA4lUwuJRNiwdOZbB+kpGM0RqxGPnzuvAObVlSllQh7DyO"
    b"Yw4pZ0s15uf+9wfJFGJMKYYQSd4+NTzasyx/C4jHrv+QORn53ZrA5Ns/+Acb/OX25QHFACjN7aqY6cxPe5i+uGgyOAEw"
    b"yYoHX/X0Ky8+eesJq04EOIdBswJDZ150juGAAuIdGlbFYNopequgT1GvAoh6FQy2xakTtE1WUDgg3gwAAHBJAJ0BKsgA"
    b"hQA+gTqYSSUjIiEntSsIoBAJQbdvEAfwAZ5uKBmy6JCeOfOAfM/ynqW20P7h+oD9e/Ww9FP+E9QD9nfWo9Qz9uvYA/ZL"
    b"rKv7H/0vYN/YL//+wB6AG2AeaP+//HfG00FeiKhi78fWkVhvLfUq/xnou5/Pzj/T+wP/Mv7f6YvsZ/Yv2R/1sZxGye+K"
    b"CNgurlFLd+jd3ptHfdWp/8Y1Xc5QU/p5z6O/ZJOY21zqqxY3kVZpDZMFLdu+LS18UskG9kj5FU3XQkI/NSOHpjw0pTZf"
    b"Oztz31GVm6Ur3vpmBW+NUrlzKiAbvwIl5JCLvl51NsXe9uVbxCC/6wxSqibJQGnVq7yKQEd8MO08io38tJWUox9jXUAG"
    b"WZV6afQNGnbHkKpZP/OqlMsiQwj/CPJGzhroOdZxA6GbLK1zhB0zNyiWlg2VeJZfap8XRvzmoNbty1vXcxpywoeuTPV1"
    b"FmIjRtG+DkjKqxCxRTEmjZulAeLTbPo6M6BqBto27Ovq26vpecDYuWW0YPcmaUWeYyWL8THEjmvXFY43PUrMhA6slMI0"
    b"Z004/LJWuktUbpX3EI1H4DDoeu9+u9QlDikZlAWYrdA/n455FGs0r6LY/usrY+KGsrWWHsc9ADpTeI4jUylfgE4wLn5B"
    b"Fp3OXPLzNA/cMWOM3wBU+ceKQrHBC5hZmA9I0ew3vZ75MJSWNEuhhWcYd2lrzpgd/CAb0/r7BcDehnJhpcllzodiUTO4"
    b"AaUI9E6c/hKRktfUZf78273Pmx5taFMCVS6ZF2e9Z7gkNCAAAP3bYPfPzvH3w8YlP6vtov7AYHGgt1FeIYKNBMTDajVe"
    b"z/d37zN698/LyObIP+X39QQhvILQmixfJx/eMOv4PIJ3kmKdP5jLgtFujktMjYXv/wPE7Vue+DbkfyQ7BE/bI2oilxXP"
    b"eeLsokoAc+9yd/YRV664YA2MCvJwtHts3HZtOGW4wVTwtwqo75XPMWpx8ktZb0nelZAnTDzSt+EW+FmFwZTBTMW0Nt2l"
    b"I9YYuXYc+VuT5cjb5BgRfFarEK36YsNM0camyDU7b35C26p7hLoS+mbumEkKXFsqjkkdUTXltHX7PWrwHOnGY4ZwbFbl"
    b"NPLfl7mCjgLE8mnIqnKt8kM21H48dajVHSWtxvv0ncVvy0tqmzUR/K2iMu4YSC6hvVRVpw/xT/R+LE7ksoOk7lVO9rVu"
    b"3KKqRAkWA+xMW+eZz+3OjdQJUHuhAMOdcw7BQI5JN/Nw3qpi5NRlcWJERoSNZZMWznCVg5Hx9ldFXBePNq+mZyPnGOab"
    b"9LTRKWQzE9x6zNXJsMySY9vZ845Y9vu9ts6/+fLJLw3Gf+iKcVP/D5u004hdxmigRFa+qmrElz505pGQ3CySD+5cycIJ"
    b"Y2LlXVWIUWVhW/B6oODNw2wswA6/XcQE9zkf0hyipBwZRgfDvfO5k7sbyLOfPvcfozEoX48OtNPV5ymVvc44VRSl49y3"
    b"zuL8W+5wbbOyyLMNVHz2BjU80QlzVCDwpC5dExnNZsqbPoSsjP/dCcpCUFrGtCw5HQnjq5cMCE7OFiSmGqM665U6F+CQ"
    b"b59N8eEkJ/XQ5gBNakr/A2fnxqcVDaTfSl0EH+OEaL+yiwamz1FQjGGwLx/6+zZwRbvK5CKkHWkB6pYr6IjUVcJYJNvJ"
    b"/AQtuvLTaUr0eTKwVnU/vlxMXNNfmQeiDAFwDO8PDMzPrZ5ZN79MuXVL5Y6d8sV/OpC+5XfOuDZcEmGweNW8q3IPMQMs"
    b"/xmjzuybZ75pVtRxR19pGPJl+3c0b9Vh3PgIWP/w6a9OJw5kbhuLBOK/WCu7pR0nruoLtIhzAUkDcOROhG/VuJ24aH8x"
    b"FeZ3+/4vd86pCm89WQSsfG1KIWwkYGRctI5O931232n2l2NHoQKezRmpVDXobtq1TN1bkdFfIMbYhrKausGF8BTyCepN"
    b"P7o5xU2r4scRep0EMEN4ONqTD2dAb1mPkyDDa5wwYtXw2qw7VepH3mWJI+TBcCzAqBIM7KN2p8r4fIubUJ+nprbRU+Ms"
    b"ohFbq0kmvBs81dHGa0WkHiqME5RmwfAshjj//5g9vu0/eRxdVmuOcmf3z1uchixVL9MaKEGVneG74FGcgVKfGWk4t+dn"
    b"UPClNDgrbP7eK2pdPFwA8J6lUiUdn5CMN3oTo9J89sO3Y3ml35zO8T/OtWcRHVi1B6qeX00IF6mX4o8VNzB8lofNMDms"
    b"r79+YDgTFDesCLszqRMI5GuEB9VA7nm/zTYwQMO3SfSgSlwbXyHGFc48aJYQNulk25iZCsAvWcXi5k//ZuWqIUVpI2Bt"
    b"5FClnWy+XgvmYs2EvVR66w48YcNiIDy8lF3Ww3OvaYSRbmBosaqcWuBexMEWoGOMsjkRVAUuTE7C3sW+7QsfjfvbAhDR"
    b"Ztg/+LAGrlMBYhuCkN058yozjDRtEEFDBIZfPZbkoAN89mnLh3W9Gg1RiKywzrcWhuC1Ll1JTd565wvuLa9ZgoBvNhLZ"
    b"BNr/4e8+oom4M3qd+ZM+SQqLR0hHkA5dtvxqg0hheZNs20OAhPjvnuT+4DPHXUsG61CRYuV8zpWcviHoqCTmdER81e/2"
    b"HdMnrqfqU6jFQUnt0jclU9rgz1LBOQoAPxQIBpHn0lUX0+1WcyceWzPYRT93Oi+fzrneQnZAy2r/JS7F2qwc/ygdvNm4"
    b"dzTAbHDb8kOHm5m/hC0A6Iyl1esc/YQ9smmx9meMTmgbqXlILbT3yHdGBFf+NZa2i8tQbZbwwKlxfrnC0xQapeXwVwg8"
    b"hmzvn/vw9NmUU2Sw2Odjn9zm3tdnDcqNpjrIH5+6FRLqPUR12BB3yduotpSt943yUCGSe1k9BhDA6PoIXKL4fCHl+ybP"
    b"Cbale7tFuAmtVRU4pBHw6RJmJGCXoXNUgwNK4NORo2n25fjpF9D6LpDfNrck8ckIhkzduTBhbsJFDQMp/O1e4y8Od/3B"
    b"eAFzVdpBuqEglnB/qI4jEi6z0GR2OCShhepkyFDS1RV7LXRIIq4A+GIG8+vx+07yYoRQPnHWkWDcvcF/7Qkq/QJjQ6le"
    b"tCni4BrMWKoGphV2bxkalthrfQbKQ9Vxhb6c2UyvCgT94iSbdsJIXM8G8c0nIw1i9M1DrUfe+7uUA7u2MNyB+yvj7bF0"
    b"jFL0R2BiqzbsUlDjb94N3pc6+5ZVYblBlW9AzWzc0NTMmCms6Mz6i2t8vJoKRlGS3WLoa4FikaNf2Oux1yXiOCWzzXtd"
    b"SvPxmsLhvJTBxI7k8bFXnFY0SelHDNKfVlOYoBXn+Mau114/Ve7xAq46mjPhO3o11j6P03CnY3AX+pkJ2YKZoTmH9t3X"
    b"RJaAvY1wNgeausEqVJL3hunXSzB+3I0bNXPpkPveKLf9RQ7y9Sfs5RdTo1M13uZh6pK3Jm1yX2jVEk6c3imFFyGMV9Ec"
    b"x+nX5aROfyjUBSZePlLSRZ3I6WDfq9t9SrHj+R2VJAT0wfZXYZ1vF4/uY49aX0LyddUoHOA9GRt9VWonqSYfXHerdJR7"
    b"JkHi+BY8o8pMbDW9aVCuDz0PTVp/JTEA61Q1TR6TZFK0MDoTJL37IW/CdmZ7y36BjArUmXqtdCN3p+JMO39rB3ZX/0gC"
    b"6FHDoDkdIYc+bazTDiC/XqHQyduvbHApe1xypRTxbK22+ryYwodqK2RD5txVKASTrAzHBtrXcanyXYYoysynCYl3r78P"
    b"tm9WoYe5o8hnYs+sw3Y80adcfsGiG4jyo66REX4vRQzNDgkOzOklhjCj6Cg8lYSj/aQbzdXpzDgjK1FfpU/0r2UTHTGU"
    b"+ZhPwjRd7FGHdssI3/Dwx0gs8HYFJDk4YS8j2ncewzVuuPiOOoA5v8JwGHApu8DX2qehvX3/002kSHk7mfYUhhOszLGJ"
    b"XTPwsFXAC3fzJ2W12+zwLLtMlb/rgzGfyWblAfgRd+Yo6YOdhPLE2bNpJA9TbrXxkGZScMKTSCxPDP+QHblRgpPKNGNw"
    b"KT/O2fBCj0/Syn8jT/XN3fBTU2dL52atZLOw9jDgQstOi9Tj6frd8YojPcPorbWf18kDaN5HcXbaXfOGYRLhKbdDN4j0"
    b"Mn2hIdWzAjD2mXFmjklEHwKPM9iPTtam4B5jHHkQnVMX1KXHMRa4v6Xo4lAPJpqaHak3HOETBPvnugrHzkGgsunOvbrE"
    b"dQysp9/yhMFEb8JxTlvnUAyJITTpCsvq1gGNkfcs/6ekz0rpbgAAAA45FLfA69ZoItUjy0imjfqT5pHgRFXqDXGdy0wt"
    b"zMQFd7PLCoYnQM+dCv3j7KMGpPxbFz88KimfG9Lvvb6IbO2UqY9jEPh4DHfp9iFCq6h0tmwU1CKzxw9rZqcW1umZD8+k"
    b"k1bXq7mLJ5RpbOO27DJxwfPg08bIK/W2kXGZ4pgpFua4gWHD/9IlDs4AAA=="
)


def pt(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, color=TEXT, size=30, **kwargs):
    return T(text, size, color, **kwargs).move_to(pt(x, y))


def panel(w, h, x, y, fill=WELL, edge=EDGE, stroke=2):
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.16,
        stroke_color=edge, stroke_width=stroke,
        fill_color=fill, fill_opacity=1,
    ).move_to(pt(x, y))


def workbench():
    return panel(12.95, 6.95, 0, 0, BOARD)


def filled_label(text, x, y, color, size=30, pad=0.20):
    badge = boxed_label(text, color, size=size, pad=pad, fill_opacity=1, stroke=0)
    badge.label.set_color(BG)
    return badge.move_to(pt(x, y))


def path(points, color=GREY, width=5):
    line = VMobject(stroke_color=color, stroke_width=width)
    return line.set_points_as_corners([pt(x, y) for x, y in points])


def bracket(left, right, y, caps, color=YELLOW):
    return path([(left, y + caps), (left, y), (right, y), (right, y + caps)], color, 4)


def position(i, left=TRACK_LEFT, width=TRACK_WIDTH, count=IDENTITY_COLUMNS):
    return left + (i + 0.5) * width / count


def sequence_track(y, color, *, left=TRACK_LEFT, width=TRACK_WIDTH, count=IDENTITY_COLUMNS,
                   height=0.60, empty=False):
    rail = panel(width + 0.13, height + 0.18, left + width / 2, y, WELL, EDGE, 1.5)
    cells = VGroup(*[
        Rectangle(
            width=width / count * 0.76, height=height * (0.84 + (i * 7 % 5) * 0.035),
            fill_color=color, fill_opacity=0.66 + (i * 13 % 7) * 0.045, stroke_width=0,
        ).move_to(pt(position(i, left, width, count), y))
        for i in range(count)
    ]) if not empty else VGroup()
    return rail, cells


def aligned_pair():
    human = sequence_track(TOP, BLUE)
    mould = sequence_track(SECOND, TEAL)
    names = VGroup(filled_label("Human LIS1", -4.83, TOP, BLUE, pad=0.16),
                   label("Mould nudF", -4.8, SECOND, TEAL))
    return human, mould, names


def match_ticks():
    return VGroup(*[
        Line(pt(position(i), SECOND + 0.30), pt(position(i), TOP - 0.30),
             color=YELLOW, stroke_width=4) for i in MATCHES
    ])


def filament(x, y, width):
    """Cross section of one mould filament with its nuclei clustered together."""
    shell = panel(width, 0.86, x, y, "#22545B", TEAL, 3)
    nuclei = VGroup(*[
        Dot(pt(x + width * dx, y + dy), radius=0.115, color=YELLOW)
        for dx, dy in ((0.04, -0.11), (0.10, 0.16), (0.17, -0.04), (0.24, 0.13), (0.29, -0.14))
    ])
    return VGroup(shell, nuclei)


def hook_picture():
    human, _, names = aligned_pair()
    empty, _ = sequence_track(SECOND, GREY, empty=True)
    brain = ImageMobject(np.array(Image.open(BytesIO(b64decode(BRAIN_IMAGE))).convert("RGBA")))
    brain.set_width(2.22).move_to(pt(5.23, 1.88))
    brain_name = label("smooth\nhuman brain", 5.25, 0.67, BLUE, 28)
    culture = filament(3.98, -1.83, 3.94)
    culture_name = filled_label("Aspergillus nidulans", 3.98, -2.79, TEAL, 29, 0.16)
    query = label("?", 0.35, 1.10, YELLOW, 48)
    link = VGroup(
        Line(pt(0.35, 1.56), pt(0.35, 1.43), color=YELLOW, stroke_width=4),
        Line(pt(0.35, 0.77), pt(0.35, 0.64), color=YELLOW, stroke_width=4),
    )
    unknown = label("?", -4.8, SECOND, TEAL, 40)
    return (*human, names[0], empty, brain, brain_name, culture, culture_name, query, link, unknown)


class S01Hook(SpokenScene):
    def construct(self):
        rail, cells, name, empty, brain, brain_name, culture, culture_name, query, link, unknown = hook_picture()
        brain.scale(0.72)
        self.add(workbench(), rail, empty, culture[0])
        self.at("how can a mold")
        self.play(FadeIn(culture[1]), run_time=0.7)
        self.at("reveal what an")
        self.play(FadeIn(cells), FadeIn(brain), run_time=1.15)
        self.at("human brain protein")
        self.play(FadeIn(query), Create(link), FadeIn(unknown), run_time=1.3)
        self.at("a gene called")
        self.play(FadeIn(name), run_time=1.1)
        self.at("children with smooth brains")
        self.play(brain.animate.scale(1 / 0.72), run_time=0.94)
        self.play(FadeIn(brain_name), run_time=1.15)
        self.at("reading its amino acid")
        full_track = bracket(TRACK_LEFT, TRACK_LEFT + TRACK_WIDTH, 2.49, -0.12, BLUE)
        letters = VGroup(*[
            filled_label(letter, -5.5 + i * 0.78, -1.83, BLUE, 32, 0.19)
            for i, letter in enumerate("VLNAQFTG")
        ])
        self.play(Create(full_track), LaggedStart(*(FadeIn(tile) for tile in letters), lag_ratio=0.14),
                  run_time=2.10)
        self.at("reveal its job")
        self.play(FadeOut(full_track), FadeOut(letters), run_time=0.7)
        self.at("the clue came from")
        self.play(FadeIn(culture_name), empty.animate.set_stroke(TEAL, width=2.5).set_fill("#27535B"),
                  run_time=1.6)
        self.finish()


class S02Title(TitleCard):
    TITLE = "Sequence Alignment and Homology Search"
    LESSON = "Sequence alignment and homology search"

    def construct(self):
        bench = workbench()
        picture = Group(*hook_picture())
        picture[3].set_stroke(TEAL, width=2.5).set_fill("#27535B")
        self.add(bench, picture)
        title = fit_text(self.TITLE, max_w=11.4, size=49, min_size=34, font=TITLE_FONT)
        title.move_to(pt(0, -0.02))
        self.play(FadeOut(picture), bench.animate.set_fill(WELL), run_time=0.20)
        self.play(FadeIn(title), run_time=0.28)
        self.wait(1.04)
        self.play(FadeOut(title), run_time=0.28)
        self.play(FadeIn(picture), bench.animate.set_fill(BOARD), run_time=0.20)


def motor(x, y, scale=1.0, cargo=True):
    """A schematic motor with two feet and a tethered nucleus."""
    body = panel(0.87, 0.44, 0, 0, "#235063", BLUE, 2.5)
    feet = VGroup(
        path([(-0.26, -0.19), (-0.39, -0.37), (-0.55, -0.37)], BLUE, 5),
        path([(0.25, -0.19), (0.35, -0.37), (0.51, -0.37)], BLUE, 5),
    )
    tether = Line(pt(0, 0.22), pt(0, 0.47), color=GREY, stroke_width=4)
    nucleus = Circle(
        radius=0.31, fill_color="#9A7828", fill_opacity=1, stroke_color=YELLOW, stroke_width=3,
    ).move_to(pt(0, 0.76))
    contents = (feet, tether, nucleus, body) if cargo else (feet, body)
    return VGroup(*contents).scale(scale, about_point=ORIGIN).shift(pt(x, y))


def motor_stage():
    mould = filament(-3.89, -1.85, 3.58)
    mutant = label("nud mutant: nuclei bunched", -3.69, -2.54, TEAL, 28)
    parts = label("other nud genes = dynein parts", -3.42, -3.02, TEXT, 28)
    rail = VGroup(
        Line(pt(-0.72, -2.18), pt(5.65, -2.18), color=TEAL, stroke_width=5),
        Line(pt(-0.72, -2.34), pt(5.65, -2.34), color=TEAL, stroke_width=5),
    )
    rail_name = label("microtubule", 4.48, -2.63, TEAL, 28)
    drive_name = label("cytoplasmic dynein motor", 2.85, -3.07, BLUE, 28)
    return mould, mutant, parts, rail, rail_name, drive_name


def partner_arrow():
    route = path([(4.11, TOP), (5.83, TOP), (5.83, -1.81)], YELLOW, 4)
    tip = Arrow(pt(5.84, -1.81), pt(4.60, -1.81), buff=0, color=YELLOW, stroke_width=4,
                max_tip_length_to_length_ratio=0.18)
    note = label("inferred partner (to be tested)", 0.84, -0.62, YELLOW, 29)
    return VGroup(route, tip), note


class S03Align(SpokenScene):
    def construct(self):
        human, mould, names = aligned_pair()
        hook = hook_picture()
        hook[3].set_stroke(TEAL, width=2.5).set_fill("#27535B")
        carry = Group(*hook[3:])
        self.add(workbench(), *human, names[0], carry)
        self.play(FadeOut(carry), run_time=0.48)
        self.at("align two protein")
        lower = VGroup(*mould).shift(RIGHT * 0.95)
        self.play(FadeIn(lower), run_time=1.1)
        self.at("position by position")
        self.play(lower.animate.shift(LEFT * 0.95), run_time=1.55)
        self.at("percent identity divides")
        heading = label("Percent identity", -3.5, -0.84, TEXT, 33)
        matching = label("matches", 0.94, -0.62, YELLOW, 30)
        span = label("full aligned span", 0.94, -1.27, TEXT, 30)
        fraction = Line(pt(-0.44, -0.95), pt(2.33, -0.95), color=GREY, stroke_width=3)
        equals = label("=", -1.02, -0.94, TEXT, 33)
        self.play(FadeIn(heading), FadeIn(equals), run_time=0.8)
        self.at("matching positions")
        self.play(FadeIn(matching), Create(fraction), run_time=0.75)
        self.at("the full span compared")
        extent = bracket(TRACK_LEFT, TRACK_LEFT + TRACK_WIDTH, -0.32, 0.11, BLUE)
        self.play(Create(extent), FadeIn(span),
                  human[0].animate.set_fill("#41596B"), mould[0].animate.set_fill("#41596B"), run_time=1.3)
        self.at("in 1995")
        date = label("1995", 4.97, 1.10, GOLD, 36)
        self.play(FadeIn(date), run_time=0.65)
        self.at("the mold gene")
        ticks = match_ticks()
        self.play(FadeIn(names[1]), run_time=0.55)
        self.play(LaggedStart(*(GrowFromCenter(tick) for tick in ticks), lag_ratio=0.075), run_time=2.65)
        self.at("42 percent identical")
        numbers = filled_label(f"= {len(MATCHES)}/{IDENTITY_COLUMNS} = {MATCH_PCT:.0f}%",
                               4.40, -0.94, YELLOW, 32, 0.17)
        scope = label("Whole protein · schematic", 2.9, -1.82, TEXT, 28)
        self.play(FadeIn(numbers), run_time=1.1)
        self.at("across the whole protein")
        self.play(FadeIn(scope), run_time=0.85)
        self.at("other nud mutants")
        self.play(FadeOut(VGroup(heading, equals, matching, span, fraction, extent, numbers, date, scope)),
                  human[0].animate.set_fill(WELL), mould[0].animate.set_fill(WELL),
                  run_time=0.65)
        mould_picture, mutant, parts, rail, rail_name, drive_name = motor_stage()
        self.play(FadeIn(mould_picture[0]), run_time=0.65)
        self.at("leave nuclei bunched")
        self.play(FadeIn(mould_picture[1]), FadeIn(mutant), run_time=0.95)
        self.at("their genes encode")
        self.play(FadeIn(parts), run_time=1.0)
        mover = motor(0.36, -1.79)
        self.at("parts of dining")
        self.play(FadeIn(mover), FadeIn(drive_name), run_time=0.85)
        self.at("a microtubule motor")
        self.play(Create(rail), FadeIn(rail_name), run_time=0.85)
        cargo_name = label("nucleus", 0.36, -0.45, YELLOW, 28)
        self.at("that moves nuclei", lead=0.18)
        self.add(cargo_name)
        cargo_train = VGroup(mover, cargo_name)
        for _ in range(3):
            self.play(cargo_train.animate.shift(RIGHT * 1.24), run_time=0.58, rate_func=smooth)
        arrow, note = partner_arrow()
        self.at("likely works with")
        self.play(FadeOut(cargo_name), run_time=0.32)
        self.play(Create(arrow), run_time=0.65)
        self.play(FadeIn(note), run_time=0.6)
        self.finish()


# Each tree uses the same branch geometry and tip order. The root is at the left.
TREE_VERTICES = {
    "root": (0.0, 0.08), "J": (0.18, 0.08), "shark_joint": (0.18, 0.79),
    "Shark": (0.78, 0.79), "B": (0.48, -0.43), "J_down": (0.18, -0.43),
    "B_up": (0.48, -0.08), "B_down": (0.48, -0.84),
    "Trout": (0.87, -0.08), "Human": (0.98, -0.84),
}
TREE_PATHS = (
    ("root", "J"), ("J", "shark_joint", "Shark"), ("J", "J_down", "B"),
    ("B", "B_up", "Trout"), ("B", "B_down", "Human"),
)


def phylogram(x, y, w, h, size=30, tip_order=("Shark", "Trout", "Human")):
    coords = {name: pt(x + w * vx, y + h * vy) for name, (vx, vy) in TREE_VERTICES.items()}
    branches = VGroup(*[
        path([coords[key][:2] for key in keys], color, 7 if size > 30 else 5)
        for keys, color in zip(TREE_PATHS, (GREY, TEAL, GREY, TEAL, BLUE))
    ])
    labels = VGroup(*[
        T(name, size, BLUE if name == "Human" else TEAL).next_to(coords[slot], RIGHT, buff=0.17)
        for name, slot in zip(tip_order, ("Shark", "Trout", "Human"))
    ])
    return coords, branches, labels


class S04Homology(SpokenScene):
    def construct(self):
        human, mould, names = aligned_pair()
        ticks = match_ticks()
        arrow, inference = partner_arrow()
        lower = VGroup(*motor_stage(), motor(4.08, -1.79), arrow, inference)
        self.add(workbench(), *human, *mould, names, ticks, lower)
        self.at("both proteins share")
        self.play(FadeOut(lower), run_time=0.55)
        # Branches leave from the right of each track, clear of the sequence labels.
        fork = VGroup(
            path([(4.13, TOP), (5.95, TOP), (5.95, -1.85), (0, -1.85), (0, -1.53)], BLUE, 5),
            path([(4.13, SECOND), (5.28, SECOND), (5.28, -1.38), (0.13, -1.38)], TEAL, 5),
        )
        origin = Dot(pt(0, -1.38), radius=0.14, color=YELLOW)
        self.play(Create(fork), GrowFromCenter(origin), run_time=1.62)
        self.at("a link called homology")
        homology = label("Homology · shared ancestor", 0, -2.56, YELLOW, 37)
        self.play(FadeIn(homology), run_time=0.9)
        self.at("shared sequences point")
        proof = filled_label("Shared ancestry and function", -1.0, -0.64, YELLOW, 31, 0.16)
        self.play(FadeIn(proof), run_time=1.35)
        self.at("but experiments must")
        test = filled_label("Experiments test the inference", -1.0, -0.64, GREEN, 31, 0.16)
        self.play(swap(proof, test, 1.3))
        self.at("comparing sequences across species")
        coords, tree, tips = phylogram(-5.40, -0.47, 8.1, 2.25, size=34)
        self.play(FadeOut(VGroup(*human, *mould, names, ticks, homology, test, fork, origin)), run_time=0.65)
        folds = VGroup(
            Line(pt(TRACK_LEFT, TOP), pt(TRACK_LEFT + TRACK_WIDTH, TOP), color=BLUE, stroke_width=7),
            Line(pt(TRACK_LEFT, SECOND), pt(TRACK_LEFT + TRACK_WIDTH, SECOND), color=TEAL, stroke_width=7),
        )
        self.add(folds)
        self.play(ReplacementTransform(folds[0], tree[4]), ReplacementTransform(folds[1], tree[1]),
                  Create(tree[0]), Create(tree[2]), Create(tree[3]), run_time=2.25)
        self.at("whose branch lengths")
        self.play(LaggedStart(*(FadeIn(tip) for tip in tips), lag_ratio=0.35), run_time=1.05)
        self.at("estimated sequence change")
        span_label = filled_label("Estimated sequence change", -0.10, 2.62, TEXT, 32)
        ruler = bracket(coords["shark_joint"][0], coords["Shark"][0], 2.04, -0.13, GREY)
        tag = scope_tag("Schematic phylogram", size=28, color=TEXT).move_to(pt(4.25, 1.95))
        self.play(Create(ruler), FadeIn(span_label), FadeIn(tag), run_time=1.3)
        self.at("relatedness lives at the nodes")
        older = Dot(coords["J"], radius=0.23, color=GOLD)
        older_name = filled_label("older ancestor\n(node J)", -4.80, -2.27, GOLD, 28, 0.16)
        older_lead = path([(-4.81, -1.78), (-4.81, -0.63), (-4.05, -0.46)], GOLD, 3)
        self.play(GrowFromCenter(older), Create(older_lead), FadeIn(older_name), run_time=1.03)
        self.at("trout and human share")
        recent = Dot(coords["B"], radius=0.24, color=YELLOW)
        recent_name = filled_label("more recent ancestor (node B)", 0.76, -2.98, YELLOW, 28, 0.16)
        leader = path([(-1.72, coords["B"][1] - 0.16), (-1.98, -1.84), (-1.98, -2.59)], YELLOW, 3)
        self.play(GrowFromCenter(recent), Create(leader), run_time=1.05)
        self.play(FadeIn(recent_name), run_time=0.8)
        self.at("than trout and shark")
        self.play(older.animate.set_color(TEXT), run_time=0.68)
        self.finish()


PRED_LEFT = -5.55
PRED_WIDTH = 11.10
PRED_COUNT = 28
PRED_Y = -0.28
SITE_INDEX = 17


def candidate():
    rail, cells = sequence_track(PRED_Y, BLUE, left=PRED_LEFT, width=PRED_WIDTH, count=PRED_COUNT, height=1.22)
    name = label("Candidate protein (schematic)", 0, -1.49, BLUE, 34)
    site = position(SITE_INDEX, PRED_LEFT, PRED_WIDTH, PRED_COUNT)
    motif = bracket(site - 0.95, site + 0.95, 0.77, -0.2)
    flag = label("kinase-preferred pattern (schematic)", 1.15, 1.36, YELLOW, 30)
    return rail, cells, name, motif, flag


def predict_card():
    q = question_card(QUESTION, color=BG, **QUESTION_STYLE)
    backdrop = panel(q.width + 0.52, q.height + 0.38, -0.5, QUESTION_STYLE["y"], GOLD, GOLD, 0)
    return VGroup(backdrop, q)


class S05PredictQ(SpokenScene):
    def construct(self):
        rail, cells, name, motif, flag = candidate()
        q = predict_card()
        self.add(workbench())
        self.at("now pause and test")
        self.play(FadeIn(rail), LaggedStart(*(FadeIn(cell) for cell in cells), lag_ratio=0.06), run_time=2.6)
        self.play(FadeIn(name), run_time=0.85)
        self.at("scans a protein sequence")
        self.play(LaggedStart(*(
            cells[i].animate.set_fill(YELLOW, opacity=1) for i in range(SITE_INDEX - 2, SITE_INDEX + 3)
        ), lag_ratio=0.16), run_time=1.7)
        self.at("flags a pattern")
        self.play(Create(motif), run_time=0.75)
        self.at("known kinases prefer")
        self.play(FadeIn(flag), run_time=0.95)
        self.at("does that match prove", lead=0.26)
        self.play(FadeIn(q), run_time=0.75)
        self.finish()


def marked_candidate():
    rail, cells, name, motif, flag = candidate()
    for i in range(SITE_INDEX - 2, SITE_INDEX + 3):
        cells[i].set_fill(YELLOW, opacity=1)
    return VGroup(rail, cells, name, motif, flag)


class S06PredictPause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(workbench(), marked_candidate())

    def construct(self):
        self.add(self.backdrop(), predict_card())
        baseline = panel(9.8, 0.29, 0, -2.93, BG, EDGE)
        progress = Rectangle(width=9.52, height=0.14, color=GOLD, fill_color=GOLD, fill_opacity=1,
                             stroke_width=0).move_to(baseline)
        self.add(baseline)
        self.play(GrowFromEdge(progress, LEFT), run_time=self.SECONDS, rate_func=linear)


class S07Limits(SpokenScene):
    def construct(self):
        previous = marked_candidate()
        q = predict_card()
        self.add(workbench(), previous, q)
        self.at("now")
        self.play(FadeOut(q), FadeOut(previous[4]), FadeOut(previous[3]), run_time=0.55)
        track, cells, name = previous[:3]
        self.play(VGroup(track, cells, name).animate.shift(UP * 2.34), run_time=0.85)
        self.at("predicted site is a guess")
        panels = TwoPanel("Bench test", "Reading the tree", colors=(GREEN, TEAL), top=0.24, bottom=-3.17, width=12)
        panels.left_frame.set_fill(WELL, opacity=1)
        panels.right_frame.set_fill(WELL, opacity=1)
        self.play(FadeIn(VGroup(panels.left_frame, panels.left_head)), run_time=0.65)
        self.at("experiments find the phosphate")
        site = position(SITE_INDEX, PRED_LEFT, PRED_WIDTH, PRED_COUNT)
        check = boxed_label("✓  phosphate found", GREEN, size=30).move_to(pt(-3.1, -1.08))
        confirmed = RoundedRectangle(width=0.39, height=1.43, corner_radius=0.1,
                                     stroke_color=GREEN, stroke_width=4).move_to(pt(site, PRED_Y + 2.34))
        self.play(Create(confirmed), cells[SITE_INDEX].animate.set_fill(GREEN, opacity=1), run_time=0.95)
        self.play(FadeIn(check), run_time=0.6)
        self.at("mammalian cell tests")
        self.play(FadeOut(check), run_time=0.5)
        drive = motor(-2.80, -2.19, scale=0.82, cargo=False)
        drive_lab = label("cytoplasmic dynein motor", -2.76, -2.83, BLUE, 28)
        lis1 = boxed_label("Human LIS1", BLUE, size=28, pad=0.15).move_to(pt(-4.60, -1.18))
        self.play(FadeIn(drive), FadeIn(drive_lab), run_time=1.04)
        self.play(FadeIn(lis1), run_time=0.66)
        self.at("binds dining")
        dock = pt(drive[-1].get_left()[0] - lis1.width / 2 - 0.15, -2.19)
        self.play(lis1.animate.move_to(dock), run_time=0.94)
        tether = Line(lis1.get_right() + RIGHT * 0.05, drive[-1].get_left() + LEFT * 0.03,
                      color=GREEN, stroke_width=5)
        self.play(Create(tether), run_time=0.32)
        self.play(FadeIn(VGroup(panels.right_frame, panels.right_head)), run_time=0.35)
        tree_area = (0.90, -1.52, 3.13, 0.84)
        coords, tree, tips = phylogram(*tree_area, size=28)
        self.play(Create(tree), FadeIn(tips), run_time=0.55)
        shared_gain = Dot((coords["J_down"] + coords["B"]) / 2, radius=0.13, color=YELLOW)
        shared_note = filled_label("homology (one gain)", 2.97, -2.79, YELLOW, 28, 0.15)
        self.at("similarity also misleads")
        self.play(GrowFromCenter(shared_gain), FadeIn(shared_note), run_time=0.45)
        self.at("separate branches gain", lead=0)
        self.play(FadeOut(shared_gain), FadeOut(shared_note), run_time=0.45)
        separate = VGroup(*[
            Line(p + DOWN * 0.16, p + UP * 0.16, color=RED, stroke_width=7)
            for p in ((coords["shark_joint"] + coords["Shark"]) / 2, (coords["B_down"] + coords["Human"]) / 2)
        ])
        separate_note = filled_label("convergence (separate gains)", 3.09, -2.79, RED, 28, 0.14)
        self.play(Create(separate[0]), Create(separate[1]), run_time=1.22)
        self.at("by convergence")
        self.play(FadeIn(separate_note), run_time=0.74)
        self.at("one gene's tree")
        self.play(FadeOut(VGroup(separate, separate_note)), run_time=0.55)
        _, _, gene_tips = phylogram(*tree_area, size=28, tip_order=("Trout", "Shark", "Human"))
        gene_note = filled_label("Gene tree can differ", 3.03, -2.79, GOLD, 28, 0.15)
        self.play(FadeOut(tips), run_time=0.45)
        self.play(tree.animate.set_stroke(GOLD), FadeIn(gene_tips), FadeIn(gene_note), run_time=1.1)
        self.at("older traits from newer")
        self.play(FadeOut(gene_tips), FadeOut(gene_note), run_time=0.58)
        self.play(Transform(tree, phylogram(*tree_area, size=28)[1]), FadeIn(tips), run_time=0.58)
        self.at("several outside relatives")
        # Make room above the scaffold for a distinct outgroup branch and tip.
        right_picture = VGroup(tree, tips)
        self.play(right_picture.animate.shift(DOWN * 0.48), run_time=0.62)
        root = coords["root"] + DOWN * 0.48
        outside = VGroup(
            path([root[:2], (0.70, root[1]), (0.70, -0.78), (3.05, -0.78)], GREY, 5),
            path([(0.70, -0.97), (2.73, -0.97)], GREY, 4),
        )
        outgroups = filled_label("Outgroups", 4.22, -0.79, TEXT, 28, 0.15)
        self.play(Create(outside), run_time=0.72)
        self.play(FadeIn(outgroups), run_time=0.6)
        self.finish()


RECEPTOR_LEFT = -5.53
RECEPTOR_WIDTH = 11.06
RECEPTOR_CELLS = 22
MEMBRANE_SPANS = (1, 4, 7, 10, 13, 16, 19)


def receptor_track(y, color):
    return sequence_track(y, color, left=RECEPTOR_LEFT, width=RECEPTOR_WIDTH,
                          count=RECEPTOR_CELLS, height=0.86)


class S08Unlocked1(SpokenScene):
    def construct(self):
        top_rail, rhodopsin = receptor_track(1.89, BLUE)
        lower_rail, adrenergic = receptor_track(-0.01, TEAL)
        self.add(workbench(), top_rail, *rhodopsin[:5])
        self.at("alignment has overturned")
        self.play(LaggedStart(*(GrowFromCenter(cell) for cell in rhodopsin[5:]), lag_ratio=0.075), run_time=2.72)
        self.at("by 1983")
        cow = label("Cow rhodopsin (1983)", 0, 2.85, BLUE, 36)
        self.play(FadeIn(cow), run_time=1.05)
        self.at("showed seven water")
        self.play(LaggedStart(*(rhodopsin[i].animate.set_fill(YELLOW, opacity=1)
                               for i in MEMBRANE_SPANS), lag_ratio=0.25), run_time=2.17)
        self.at("thought to mark light")
        light = boxed_label("Light only?", GOLD, size=35, pad=0.18).move_to(pt(0, -2.35))
        self.play(FadeIn(light), run_time=1.05)
        self.at("in 1986")
        self.play(FadeIn(lower_rail), run_time=1.5)
        self.at("duke lab and a", lead=0.52)
        self.play(LaggedStart(*(GrowFromCenter(cell) for cell in adrenergic), lag_ratio=0.09), run_time=2.0)
        self.at("cloned a beta")
        beta = label("Beta-adrenergic receptor (1986)", 0, -0.96, TEAL, 34)
        self.play(FadeIn(beta), run_time=1.05)
        self.at("this adrenaline receptor")
        self.play(LaggedStart(*(adrenergic[i].animate.set_fill(YELLOW, opacity=1)
                               for i in MEMBRANE_SPANS), lag_ratio=0.23), run_time=2.62)
        spans = label("7 membrane spans (schematic)", 0, 0.93, YELLOW, 30)
        self.at("seven spans")
        self.play(FadeIn(spans), run_time=0.83)
        self.at("showing the plan")
        signal = boxed_label("Signals through G proteins", GREEN, size=34, pad=0.23).move_to(light)
        self.play(swap(light, signal, 1.85))
        self.finish()


TAIL_LABELS = ("T-cell zeta", "CD3 gamma & delta", "B-cell Ig-alpha", "Mast-cell IgE chains")
TAILS = ("AYSELEWRQPAYTLL", "GYKDLSEVRPDYTII", "NYSHLRTAQESYVLL", "DYKDLQPKTRGYEII")
TAIL_LEVELS = (1.93, 0.74, -0.45, -1.64)
TAIL_LEFT = -2.08
TAIL_WIDTH = 7.39
TYROSINES = (1, 11)


def tail_strips():
    rows, names = [], []
    for i, (sequence, name, y) in enumerate(zip(TAILS, TAIL_LABELS, TAIL_LEVELS)):
        color = BLUE if i == 0 else TEAL
        rail = panel(TAIL_WIDTH + 0.12, 0.88, TAIL_LEFT + TAIL_WIDTH / 2, y, WELL, EDGE)
        cells = VGroup()
        for j, letter in enumerate(sequence):
            x = position(j, TAIL_LEFT, TAIL_WIDTH, len(sequence))
            tile = panel(0.42, 0.63, x, y, TILE, color, 1.3)
            cells.add(VGroup(tile, M(letter, 28, TEXT).move_to(tile)))
        rows.append(VGroup(rail, cells))
        names.append(label(name, -5.95, y, color, 28).align_to(pt(-5.95, y), LEFT))
    return rows, names


def shared_motif():
    left, right = (position(i, TAIL_LEFT, TAIL_WIDTH, len(TAILS[0])) for i in TYROSINES)
    spacing = bracket(left, right, -2.33, 0.13)
    motif = label("Shared motif · two spaced tyrosines (schematic)", 0.7, -2.90, YELLOW, 31)
    return spacing, motif


def reth_credit():
    return label("Michael Reth · Nature, 1989", 0, 2.89, GOLD, 31)


class S09Unlocked2(SpokenScene):
    def construct(self):
        tails, names = tail_strips()
        self.add(workbench())
        offsets = (0.63, 0.13, 0.79, 0.29)
        for tail, offset in zip(tails, offsets):
            tail.shift(RIGHT * offset)
        self.at("alignment also works")
        self.play(FadeIn(tails[0], shift=RIGHT * 0.20), run_time=1.65)
        self.at("share only a short pattern")
        focus = filled_label("Short shared pattern", 0.66, 0.70, YELLOW, 36, 0.21)
        self.play(FadeIn(focus), run_time=1.35)
        self.at("in 1989")
        date = reth_credit()
        self.play(FadeIn(date), run_time=1.10)
        self.at("michael reath published")
        published = filled_label("Published tail sequences", 0.66, 0.70, TEXT, 34, 0.21)
        self.play(swap(focus, published, 1.6))
        self.at("he lined up")
        self.play(FadeOut(published), run_time=0.45)
        self.at("from t cell")
        self.play(FadeIn(names[0]), FadeIn(tails[1]), run_time=0.80)
        self.play(FadeIn(names[1]), run_time=0.40)
        self.at("b cell and")
        self.play(FadeIn(tails[2]), run_time=0.58)
        self.play(FadeIn(names[2]), run_time=0.45)
        self.at("mass cell ige")
        self.play(FadeIn(tails[3]), run_time=0.68)
        self.play(FadeIn(names[3]), run_time=0.50)
        self.at("across every chain")
        self.play(*(tail.animate.shift(LEFT * offset) for tail, offset in zip(tails, offsets)), run_time=1.40)
        self.at("one conserved motif", lead=0.15)
        self.play(*(row[1][col][0].animate.set_fill("#745C22").set_stroke(YELLOW, width=2.8)
                    for row in tails for col in TYROSINES), run_time=1.16)
        self.at("two tyrosines")
        spacing, motif = shared_motif()
        self.play(Create(spacing), run_time=0.9)
        self.at("a characteristic spacing")
        self.play(FadeIn(motif), run_time=0.9)
        self.finish()


def genome_plot():
    return Plot(box=(-4.96, 5.64, -1.67, 2.14), xr=(0, 3), yr=(0, 3),
                yticks=[(0, "0"), (1, "1×"), (2, "2×"), (3, "3×")],
                size=28, color=TEXT, stroke=3)


def genome_bar(plot, x, color, ratio):
    base, top = plot.pt(x, 0), plot.pt(x, ratio)
    return Rectangle(width=2.78, height=top[1] - base[1], stroke_width=0,
                     fill_color=color, fill_opacity=0.81).move_to((base + top) / 2)


def genome_sample(x, y, color):
    rail, strips = sequence_track(y, color, left=x - 1.94, width=3.88, count=12, height=0.51)
    return VGroup(rail, strips)


class S10Unlocked3(SpokenScene):
    def construct(self):
        plot = genome_plot()
        tails, names = tail_strips()
        for row in tails:
            for i in TYROSINES:
                row[1][i][0].set_fill("#745C22").set_stroke(YELLOW, width=2.8)
        tail_comparison = VGroup(*tails, *names, *shared_motif(), reth_credit())
        self.add(workbench(), tail_comparison)
        self.at("scaling homology search")
        self.play(FadeOut(tail_comparison, scale=0.78, shift=UP * 0.29), run_time=1.05)
        human = genome_sample(-2.99, 0.15, BLUE)
        others = VGroup(*[genome_sample(2.67, y, TEAL) for y in (1.62, 0.66, -0.30, -1.26)])
        self.play(FadeIn(human), run_time=1.22)
        self.at("tracks family growth")
        self.play(LaggedStart(*(FadeIn(row) for row in others), lag_ratio=0.24), run_time=1.65)
        self.at("in 2007")
        study = filled_label("Amit, Wides & Yarden · 2007", 0, 2.73, GOLD, 34, 0.18)
        self.play(FadeIn(study), run_time=0.95)
        self.at("compared human and")
        compared = filled_label("Human vs 4 invertebrates", 0, 2.73, TEXT, 34, 0.18)
        human_name = label("Human", -2.99, 0.89, BLUE, 32)
        others_name = label("4 invertebrates", 2.67, -2.04, TEAL, 32)
        self.play(swap(study, compared, 1.25), FadeIn(human_name), FadeIn(others_name))
        self.at("adjusting for gene count", lead=0.58)
        adjusted = label("Human vs 4 invertebrates · gene-count adjusted (2007)", 0, 2.82, TEXT, 31)
        base = DashedLine(plot.pt(0, 1), plot.pt(3, 1), color=GREY, stroke_width=4, dash_length=0.15)
        ref_range = Rectangle(width=plot.x1 - plot.x0, height=plot.pt(0, 1)[1] - plot.y0,
                              stroke_width=0, fill_color=WELL, fill_opacity=1)
        ref_range.move_to((plot.pt(0, 0) + plot.pt(3, 1)) / 2)
        self.play(FadeOut(VGroup(human, others, human_name, others_name)),
                  swap(compared, adjusted, 0.78), run_time=0.78)
        self.play(FadeIn(ref_range), Create(plot.axes), Create(plot.ticks), FadeIn(plot.tick_labels),
                  Create(base), run_time=1.46)
        self.at("human receptor tyrosine kinases", lead=0.58)
        rtk = genome_bar(plot, 0.85, BLUE, 2.9)
        rtk_name = label("Receptor tyrosine kinases\n(RTKs)", plot.pt(0.85, 0)[0], -2.16, BLUE, 30)
        self.play(FadeIn(rtk_name), run_time=0.58)
        self.play(GrowFromEdge(rtk, DOWN), run_time=1.80)
        self.at("expanded about")
        rtk_ratio = label("≈ 2.9×", plot.pt(0.85, 0)[0], 1.62, BG, 42, weight=BOLD)
        self.play(FadeIn(rtk_ratio), run_time=1.06)
        self.at("total protein kinases", lead=0.48)
        total = genome_bar(plot, 2.19, TEAL, 1.2)
        total_name = label("Total protein kinases", plot.pt(2.19, 0)[0], -2.16, TEAL, 30)
        self.play(FadeIn(total_name), run_time=0.54)
        self.play(GrowFromEdge(total, DOWN), run_time=1.2)
        self.at("rose only about")
        total_ratio = label("≈ 1.2×", plot.pt(2.19, 0)[0], 0.12, TEAL, 39, weight=BOLD)
        self.play(FadeIn(total_ratio), run_time=1.05)
        self.at("too small to be significant")
        significance = label("Not significant", plot.pt(2.19, 0)[0], 0.72, TEXT, 30)
        self.play(FadeIn(significance), run_time=0.88)
        self.at("aligned sequences turn")
        clue = filled_label("Sequence match", -3.10, -3.02, YELLOW, 30, 0.15)
        test = filled_label("A clue experiments can test", 2.62, -3.02, GREEN, 30, 0.15)
        arrow = Arrow(clue.get_right() + RIGHT * 0.15, test.get_left() + LEFT * 0.15,
                      buff=0, color=GREY, stroke_width=5)
        self.play(FadeIn(clue), run_time=1.26)
        self.at("into clues experiments")
        self.play(GrowArrow(arrow), run_time=0.62)
        self.play(FadeIn(test), run_time=0.88)
        self.finish()


class S11End(EndCard):
    LINE = "Shared sequences point to ancestry and function; experiments prove them."
