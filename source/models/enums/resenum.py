from enum import Enum
class responsesignal(Enum):
    filenotsupported="file type not supported"
    filesizelarge="file size it to large"
    rightfile="upload has done"
    filefailed="file uploaded failed" 
    processing_field="processing_failed"
    processing_done="processing_done"