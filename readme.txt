http://127.0.0.1:5000/api/v1/products/
http://127.0.0.1:5000/api/v1/products/1
http://127.0.0.1:5000/api/v1/aggregate/all/
http://127.0.0.1:5000/api/v1/aggregate/brand/
http://127.0.0.1:5000/api/v1/aggregate/category/
http://127.0.0.1:5000/api/v1/aggregate/cocoa/

получить все товары

Invoke-RestMethod http://127.0.0.1:5000/api/v1/products/

получить по id

Invoke-RestMethod http://127.0.0.1:5000/api/v1/products/1

создание

$body = @{product_name="Тестовый шоколад"; brand_id=1; category_id=1; cocoa_percent=75; weight_g=100} | ConvertTo-Json; $result = Invoke-RestMethod -Method POST -Uri "http://127.0.0.1:5000/api/v1/products/" -ContentType "application/json" -Body $body; $id = $result.product.product_id; $result; "Создан ID: $id"

обновление

$body = @{product_name="New chocolatey"; cocoa_percent=85; weight_g=150} | ConvertTo-Json; Invoke-RestMethod -Method PUT -Uri "http://127.0.0.1:5000/api/v1/products/$id" -ContentType "application/json" -Body $body

удаление

Invoke-RestMethod -Method DELETE -Uri "http://127.0.0.1:5000/api/v1/products/$id"

Invoke-RestMethod "http://127.0.0.1:5000/api/v1/products/$id"