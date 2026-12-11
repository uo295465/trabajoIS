This is ApacheBench, Version 2.3 <$Revision: 1923142 $>
Copyright 1996 Adam Twiss, Zeus Technology Ltd, http://www.zeustech.net/
Licensed to The Apache Software Foundation, http://www.apache.org/

Benchmarking 127.0.0.1 (be patient).....done


Server Software:        nginx/1.28.3
Server Hostname:        127.0.0.1
Server Port:            443
SSL/TLS Protocol:       TLSv1.3,TLS_AES_256_GCM_SHA384,2048,256

Document Path:          /api/health
Document Length:        39 bytes

Concurrency Level:      2
Time taken for tests:   2.232 seconds
Complete requests:      100
Failed requests:        0
Keep-Alive requests:    100
Total transferred:      20200 bytes
HTML transferred:       3900 bytes
Requests per second:    44.80 [#/sec] (mean)
Time per request:       44.644 [ms] (mean)
Time per request:       22.322 [ms] (mean, across all concurrent requests)
Transfer rate:          8.84 [Kbytes/sec] received

Connection Times (ms)
              min  mean[+/-sd] median   max
Connect:        0    0   1.0      0       9
Processing:    23   44   6.8     42      62
Waiting:       23   44   6.8     42      62
Total:         23   44   6.7     42      62

Percentage of the requests served within a certain time (ms)
  50%     42
  66%     45
  75%     47
  80%     49
  90%     55
  95%     58
  98%     60
  99%     62
 100%     62 (longest request)
