#!/bin/bash

((curl -X GET "https://api.hh.ru/vacancies?search_field=name&text=!data+science&per_page=20") | jq '{page: .page, found: .found, clusters: .clusters, arguments: .arguments, per_page: .per_page, pages: .pages, items: .items}') > hh.json