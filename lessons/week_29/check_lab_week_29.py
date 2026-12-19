"""Check your Week 29 lab. From the course folder run:

    python3 lessons/week_29/check_lab_week_29.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(29, "Meridian branch status desk")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqdVsGO2jAQ/ZVRTomaItgj0h52VxwqVXvYVr0AWplkUiwcO7UdKFrtv3fsOIRAYLcgoSj2"
    "+M2b5/Fz3iKjap1hNIWIl5XSFpjZy4yrhVzIMFJLbi0a64YywYyBH5bZ2vykMRO3s6NvRglm"
    "MX9oANzsEzOYTBcS6OdxIccCXPSr0jnq2KAo2gD3y1SOBu5hvogeF1EKi+j5oXmGB40uu3CN"
    "phaW4tmO8QP1kXt5LZSOMyUEZjb2sCkYVlYCXwu02TqFSeL+HZjjMqLqUNvZn5qJuEFPYR4f"
    "2KwWEa2KW1rPSmLzHuixdv4ofnktR2B2td7ECT8gIZaV3Z9JeJbiA23my1Nh7pJGnPnFzIKX"
    "3J5l7oIIf8XzHKWv7zjmwLBgXJBOGSMWOfjMpFUXSBAggUuIxyl8nZxi7LhdH5f6wrhBE/9i"
    "osaZ1kqfLvAEP1DCq05yHOinIEOTDG+AS3RFhpVWmwsaaMcXXmppedkQJjGa+J4MF+o8XngK"
    "/dkqm2zdORgssUK2Oa8ws3yLdOzcLD3GRweY9tMf4GUL2AdVK6pii4OaSCWFIoCAn3r4foiH"
    "H7GqQpk3GCe1N8y+3MOkPxGYluxvfIx+stzq/YdtYwRiFY+T8ziNttbSe1h/suCSeA9CN3y/"
    "er6DNjjr2UHnCu7x1DdDtTOftsKwD+1hv+aCBOs8MEshS/yxzNyx9DhXrS12AqehROeKdymM"
    "k+EVT4oaOjii2+K0wb/UlRq3qA2eNaZGlu+dBqH62RaljZPhVvSeM9iIvPDp4f6+kfxiT/h8"
    "XuP4pB9QGJwOtYhbYPAsvtc7/3/BzXsXRgo9J//kFde1WO8KewxXGL1ETnxD3wrzt0iy0n81"
    "HH0KjLqL3QULtkLhQgLJKfipFPK6EjyjTwUDTOb+EvV99V2pTV15T3PrazI6l6tdHy3fU7iS"
    "2F+Hw4mZBD8LghsbtDbkUbek8XffcBo/ZYCG1Q4m4K44eqHSkBjsm025qbJWkgFJ7Ro1+AAD"
    "lVYV+03C3pLEndYL6lkoFenmywsOT2NKZuQfbgeJwx4UHUnBqltSh+M8nL1pUQMbsl0ynqq2"
    "TR/Bbo0ysCGD5WYNys0VcOjAAR7L93+6gV5D"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The collector", ["collect"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("StatusTests", "test_pending", at_least=5)

lab.part("Part 3 · Limits and failures")
lab.tests_run()
lab.text("RATE_LIMIT", "explain why the limit is not a rate", low=1, high=3)
lab.text("FAILURE_UNDER_GATHER", "discuss an unexpected failure under gather", low=2, high=4)
lab.text("TIMEOUT_MEANING", "explain what a timeout can establish", low=1, high=3)
lab.text("LARGE_LIST", "recommend a bounded input strategy", low=1, high=3)

lab.finish()
