from app.db.database import Base
from sqlalchemy import Integer, String, Enum, ForeignKey, Date, DateTime, func, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum
from datetime import date,datetime
from sqlalchemy.dialects.postgresql import ARRAY


class CompanyType(enum.Enum):
    start_up = "start_up"
    mnc = "mnc"


class JobSource(enum.Enum):
    yc = "yc"
    recruiter_linkedin_post = "recruiter_linkedin_post"
    linkedin_jobs = "linkedin_jobs"
    career_page = "career_page"
    google_search = "google_search"
    twitter = "twitter"


class JobType(enum.Enum):
    full_time = "full_time"
    part_time = "part_time"
    contract = "contract"

class JobMode(enum.Enum):
    in_office = "in_office"
    hybrid = "hybrid"
    remote = "remote"



class Company(Base):

    __tablename__ = "companies"

    id : Mapped[int] = mapped_column(Integer,autoincrement=True,primary_key=True)
    name : Mapped[str] = mapped_column(String,unique=True,nullable=False)
    company_type : Mapped[CompanyType] = mapped_column(Enum(CompanyType,name="company_type"),nullable=False)

    jobs : Mapped[list["Job"]] = relationship(back_populates="company")


class Job(Base):

    __tablename__ = "jobs"

    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    jobId : Mapped[int] = mapped_column(Integer,unique=True,nullable=False)
    link : Mapped[str] = mapped_column(String,unique=True,nullable=False)
    company_id : Mapped[int] = mapped_column(ForeignKey("companies.id"))
    location : Mapped[str] = mapped_column(String,nullable=False)
    date_posted : Mapped[date] = mapped_column(Date,nullable=True)
    last_date : Mapped[date] = mapped_column(Date,nullable=True)
    source : Mapped[JobSource] = mapped_column(Enum(JobSource,name="job_source"),nullable=False)
    job_type : Mapped[JobType] = mapped_column(Enum(JobType,name="job_type"),default=JobType.full_time,nullable=False)
    job_mode : Mapped[JobMode] = mapped_column(Enum(JobMode,name="job_mode"),default=JobMode.in_office,nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    job_description : Mapped["JobDescription"] = relationship(back_populates="job")
    company : Mapped["Company"] = relationship(back_populates="jobs")
    recruiters : Mapped[list["Recruiter"]] = relationship(back_populates="job")


class JobDescription(Base):

    __tablename__ = "job_description"

    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    content : Mapped[dict] = mapped_column(JSON,nullable=False,default=dict)
    hard_skills : Mapped[list[str]] = mapped_column(ARRAY(String),nullable=True,default=list)
    soft_skills : Mapped[list[str]] = mapped_column(ARRAY(String),nullable=True,default=list)
    job_id : Mapped[int] = mapped_column(ForeignKey("jobs.id"),unique=True,nullable=False)

    job : Mapped["Job"] = relationship(back_populates="job_description")



class Recruiter(Base):

    __tablename__ = "recruiters"

    id : Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    name : Mapped[str] = mapped_column(String,nullable=False)
    email : Mapped[str] = mapped_column(String,nullable=False)
    job_id : Mapped[int] = mapped_column(ForeignKey("jobs.id"))
    linked_in : Mapped[str] = mapped_column(String,nullable=True)
    twitter : Mapped[str] = mapped_column(String,nullable=True)
    phone_number : Mapped[int] = mapped_column(Integer,nullable=True)

    job : Mapped["Job"] = relationship(back_populates="recruiters")


